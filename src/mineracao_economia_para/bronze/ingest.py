"""Ingestão, verificação de integridade e manifesto da camada Bronze."""

import hashlib
import json
import logging
import os
import shutil
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import requests

from ..common.paths import check_directories
from ..common.settings import load_settings, load_sources

CHUNK_SIZE = 1024 * 1024
DEFAULT_TIMEOUT = (15.0, 120.0)


def compute_sha256(path: Path, chunk_size: int = CHUNK_SIZE) -> tuple[str, int]:
    """Calcular checksum SHA-256 e tamanho em bytes sem carregar o arquivo inteiro."""
    digest = hashlib.sha256()
    total_bytes = 0
    with path.open("rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
            total_bytes += len(chunk)
    return digest.hexdigest(), total_bytes


def resolve_source_url(source: dict[str, Any]) -> str:
    """Obter URL de download a partir de config/sources.yaml."""
    url = source.get("url")
    if isinstance(url, str) and url.strip():
        resolved = url.strip()
    else:
        directory = source.get("directory")
        resource = source.get("resource")
        if not isinstance(directory, str) or not isinstance(resource, str):
            raise ValueError(f"Fonte '{source.get('id')}' sem URL ou diretório/recurso.")
        resolved = f"{directory.rstrip('/')}/{resource.lstrip('/')}"
    if not resolved.startswith(("http://", "https://")):
        raise ValueError(f"URL inválida para fonte '{source.get('id')}': {resolved}")
    return resolved


def download_file(
    url: str,
    destination: Path,
    timeout: tuple[float, float] = DEFAULT_TIMEOUT,
) -> dict[str, Any]:
    """Baixar arquivo via HTTP em streaming com verificação de tamanho e escrita atômica."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    part_path = destination.with_name(f"{destination.name}.part")
    digest = hashlib.sha256()
    total_bytes = 0
    try:
        with requests.get(url, stream=True, timeout=timeout) as response:
            response.raise_for_status()
            content_length_raw = response.headers.get("Content-Length")
            expected_bytes = (
                int(content_length_raw)
                if content_length_raw and content_length_raw.isdigit()
                else None
            )
            with part_path.open("wb") as handle:
                for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                    if chunk:
                        handle.write(chunk)
                        digest.update(chunk)
                        total_bytes += len(chunk)
            if total_bytes == 0:
                raise RuntimeError(f"Download vazio recebido de {url}.")
            if expected_bytes is not None and total_bytes != expected_bytes:
                raise RuntimeError(
                    f"Download incompleto de {url}: {total_bytes} de {expected_bytes} bytes."
                )
            source_last_modified = response.headers.get("Last-Modified")
    except (requests.RequestException, OSError, ValueError, RuntimeError) as exc:
        if part_path.exists():
            part_path.unlink()
        if isinstance(exc, RuntimeError):
            raise
        raise RuntimeError(f"Falha ao baixar {url}: {exc}") from exc

    os.replace(part_path, destination)
    return {
        "sha256": digest.hexdigest(),
        "size_bytes": total_bytes,
        "source_last_modified": source_last_modified,
        "collected_at_utc": datetime.now(UTC).isoformat(),
    }


def copy_verified_file(
    source_path: Path,
    destination: Path,
    expected_sha256: str | None,
) -> tuple[str, int]:
    """Copiar arquivo local preservando metadados de tempo após validar integridade."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    part_path = destination.with_name(f"{destination.name}.part")
    try:
        shutil.copy2(source_path, part_path)
        copied_sha256, copied_bytes = compute_sha256(part_path)
        if expected_sha256 and copied_sha256 != expected_sha256:
            raise RuntimeError(
                f"Falha de integridade ao copiar {source_path}: "
                f"{copied_sha256} != {expected_sha256}."
            )
    except (OSError, RuntimeError):
        if part_path.exists():
            part_path.unlink()
        raise
    os.replace(part_path, destination)
    return copied_sha256, copied_bytes


def _load_previous_manifest(manifest_path: Path) -> dict[str, dict[str, Any]]:
    if not manifest_path.is_file():
        return {}
    try:
        payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    entries = payload.get("sources") if isinstance(payload, dict) else None
    if not isinstance(entries, list):
        return {}
    return {
        entry["source_id"]: entry
        for entry in entries
        if isinstance(entry, dict) and isinstance(entry.get("source_id"), str)
    }


def _ingest_source(
    source: dict[str, Any],
    root: Path,
    bronze_dir: Path,
    metadata_dir: Path,
    previous_entries: dict[str, dict[str, Any]],
    logger: logging.Logger,
) -> dict[str, Any]:
    source_id = source["id"]
    resource = source.get("resource")
    if not isinstance(resource, str) or not resource.strip():
        raise ValueError(f"Fonte '{source_id}' requer o campo resource.")
    url = resolve_source_url(source)
    expected_sha256 = source.get("expected_sha256")
    ref_last_modified = source.get("reference_last_modified")
    fmt = source.get("format") or Path(resource).suffix.lstrip(".")
    target_path = bronze_dir / source_id / resource
    cache_path = metadata_dir / "local" / "mission_02" / resource
    previous = previous_entries.get(source_id, {})
    now_utc = datetime.now(UTC).isoformat()

    if target_path.exists():
        sha256, size_bytes = compute_sha256(target_path)
        if expected_sha256 and sha256 != expected_sha256:
            # Preservar snapshots previamente registrados como divergentes sem sobrescrever.
            if previous.get("sha256") == sha256 and previous.get("status") == "downloaded_diverged":
                status = "reused_divergent_bronze"
                matches_ref = False
                logger.warning(
                    "Bronze %s: snapshot divergente preservado sem sobrescrita (sha256=%s).",
                    source_id,
                    sha256,
                )
            else:
                raise RuntimeError(
                    f"Snapshot existente em {target_path} diverge do checksum de referência "
                    f"({sha256} != {expected_sha256}); sobrescrita bloqueada."
                )
        else:
            status = "reused_bronze"
            matches_ref = True if expected_sha256 else None
            logger.info(
                "Bronze %s: snapshot válido reutilizado (%d bytes, sha256=%s).",
                source_id,
                size_bytes,
                sha256,
            )
        collected_at_utc = previous.get("collected_at_utc") or now_utc
        source_last_modified = previous.get("source_last_modified") or ref_last_modified
    elif cache_path.is_file():
        cache_sha256, _ = compute_sha256(cache_path)
        if expected_sha256 and cache_sha256 != expected_sha256:
            logger.warning(
                "Bronze %s: cache local %s diverge do checksum esperado; iniciando download.",
                source_id,
                cache_path.name,
            )
            dl = download_file(url, target_path)
            sha256 = dl["sha256"]
            size_bytes = dl["size_bytes"]
            collected_at_utc = dl["collected_at_utc"]
            source_last_modified = dl["source_last_modified"]
            matches_ref = sha256 == expected_sha256
            status = "downloaded" if matches_ref else "downloaded_diverged"
        else:
            sha256, size_bytes = copy_verified_file(cache_path, target_path, expected_sha256)
            collected_at_utc = now_utc
            source_last_modified = ref_last_modified
            matches_ref = True if expected_sha256 else None
            status = "reused_mission_02_cache"
            logger.info(
                "Bronze %s: arquivo local da Missão 02 verificado e copiado (%d bytes, sha256=%s).",
                source_id,
                size_bytes,
                sha256,
            )
    else:
        logger.info("Bronze %s: baixando de %s.", source_id, url)
        dl = download_file(url, target_path)
        sha256 = dl["sha256"]
        size_bytes = dl["size_bytes"]
        collected_at_utc = dl["collected_at_utc"]
        source_last_modified = dl["source_last_modified"]
        if expected_sha256 and sha256 != expected_sha256:
            matches_ref = False
            status = "downloaded_diverged"
            logger.warning(
                "Bronze %s: fonte atualizada na origem (sha256=%s, referência=%s). "
                "Divergência registrada no manifesto.",
                source_id,
                sha256,
                expected_sha256,
            )
        else:
            matches_ref = True if expected_sha256 else None
            status = "downloaded"
            logger.info(
                "Bronze %s: download concluído e verificado (%d bytes, sha256=%s).",
                source_id,
                size_bytes,
                sha256,
            )

    return {
        "source_id": source_id,
        "dataset": source.get("dataset"),
        "url": url,
        "format": fmt,
        "relative_path": target_path.relative_to(root).as_posix(),
        "size_bytes": size_bytes,
        "sha256": sha256,
        "expected_sha256": expected_sha256,
        "matches_reference_snapshot": matches_ref,
        "status": status,
        "collected_at_utc": collected_at_utc,
        "last_verified_at_utc": now_utc,
        "source_last_modified": source_last_modified,
    }


def run_bronze(root: Path, logger: logging.Logger | None = None) -> dict[str, Any]:
    """Executar coleta, validação de integridade e registro do manifesto da Bronze."""
    log = logger or logging.getLogger("mineracao_economia_para")
    root = root.resolve()
    settings = load_settings(root)
    check_directories(settings.paths)
    sources = load_sources(root)

    manifest_path = settings.paths["metadata"] / "bronze_manifest.json"
    previous_entries = _load_previous_manifest(manifest_path)

    entries = [
        _ingest_source(
            source=source,
            root=root,
            bronze_dir=settings.paths["bronze"],
            metadata_dir=settings.paths["metadata"],
            previous_entries=previous_entries,
            logger=log,
        )
        for source in sources
    ]

    manifest = {
        "stage": "bronze",
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "privacy_note": (
            "Arquivos brutos mantidos exclusivamente fora do Git. "
            "A coluna CPF_CNPJ da ANM será descartada na Silver."
        ),
        "sources": entries,
    }
    manifest_tmp = manifest_path.with_name(f"{manifest_path.name}.part")
    manifest_tmp.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    os.replace(manifest_tmp, manifest_path)
    return manifest
