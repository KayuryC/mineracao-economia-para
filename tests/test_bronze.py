import hashlib
import json
import subprocess
import sys

import pytest
import requests
import yaml

from mineracao_economia_para.bronze import compute_sha256, run_bronze


class FakeResponse:
    def __init__(
        self,
        payload: bytes,
        status_code: int = 200,
        headers: dict[str, str] | None = None,
        chunks: list[bytes] | None = None,
    ):
        self._payload = payload
        self.status_code = status_code
        self.headers = headers or {}
        self._chunks = chunks

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"HTTP {self.status_code}")

    def iter_content(self, chunk_size: int = 1024):
        if self._chunks is not None:
            yield from self._chunks
        else:
            yield self._payload


def _write_test_sources(checkout, sources: list[dict]) -> None:
    (checkout / "config" / "sources.yaml").write_text(
        yaml.safe_dump({"sources": sources}, sort_keys=False),
        encoding="utf-8",
    )


def test_compute_sha256(tmp_path):
    sample = tmp_path / "sample.csv"
    payload = b"ano,municipio,valor\n2021,Belem,100\n"
    sample.write_bytes(payload)

    digest, size = compute_sha256(sample, chunk_size=8)

    assert size == len(payload)
    assert digest == hashlib.sha256(payload).hexdigest()


def test_reuse_mission_02_cache_and_idempotent_rerun(checkout, monkeypatch):
    anm_bytes = b"ano,uf,valor\n2021,PA,250\n"
    ibge_bytes = b"PK\x03\x04conteudo-zip-sintetico"
    anm_hash = hashlib.sha256(anm_bytes).hexdigest()
    ibge_hash = hashlib.sha256(ibge_bytes).hexdigest()

    _write_test_sources(
        checkout,
        [
            {
                "id": "anm",
                "name": "ANM",
                "status": "approved",
                "dataset": "CFEM",
                "url": "https://example.invalid/cfem.csv",
                "resource": "cfem.csv",
                "format": "csv",
                "expected_sha256": anm_hash,
                "reference_last_modified": "Sun, 06 Dec 2026 09:03:15 GMT",
            },
            {
                "id": "ibge",
                "name": "IBGE",
                "status": "approved",
                "dataset": "PIB",
                "url": "https://example.invalid/pib.zip",
                "resource": "pib.zip",
                "format": "zip",
                "expected_sha256": ibge_hash,
                "reference_last_modified": "Tue, 19 Dec 2023 13:00:01 GMT",
            },
        ],
    )

    cache_dir = checkout / "data" / "metadata" / "local" / "mission_02"
    cache_dir.mkdir(parents=True)
    (cache_dir / "cfem.csv").write_bytes(anm_bytes)
    (cache_dir / "pib.zip").write_bytes(ibge_bytes)

    def fail_if_called(*args, **kwargs):
        raise AssertionError("HTTP download não deveria ocorrer quando há cache válido.")

    monkeypatch.setattr(requests, "get", fail_if_called)

    first = run_bronze(checkout)
    assert [s["status"] for s in first["sources"]] == [
        "reused_mission_02_cache",
        "reused_mission_02_cache",
    ]
    assert (checkout / "data" / "bronze" / "anm" / "cfem.csv").read_bytes() == anm_bytes
    assert (checkout / "data" / "bronze" / "ibge" / "pib.zip").read_bytes() == ibge_bytes

    manifest_file = checkout / "data" / "metadata" / "bronze_manifest.json"
    assert manifest_file.is_file()
    first_collected = {s["source_id"]: s["collected_at_utc"] for s in first["sources"]}

    second = run_bronze(checkout)
    assert [s["status"] for s in second["sources"]] == ["reused_bronze", "reused_bronze"]
    for entry in second["sources"]:
        assert entry["collected_at_utc"] == first_collected[entry["source_id"]]
        assert entry["matches_reference_snapshot"] is True


def test_simulated_download_and_divergent_upstream_hash(checkout, monkeypatch):
    expected_bytes = b"snapshot-referencia"
    upstream_bytes = b"snapshot-atualizado-na-origem"
    expected_hash = hashlib.sha256(expected_bytes).hexdigest()
    upstream_hash = hashlib.sha256(upstream_bytes).hexdigest()

    _write_test_sources(
        checkout,
        [
            {
                "id": "anm",
                "name": "ANM",
                "status": "approved",
                "dataset": "CFEM",
                "url": "https://example.invalid/cfem.csv",
                "resource": "cfem.csv",
                "format": "csv",
                "expected_sha256": expected_hash,
            },
            {
                "id": "ibge",
                "name": "IBGE",
                "status": "approved",
                "dataset": "PIB",
                "url": "https://example.invalid/pib.zip",
                "resource": "pib.zip",
                "format": "zip",
                "expected_sha256": upstream_hash,
            },
        ],
    )

    def fake_get(url, stream=True, timeout=None):
        payload = upstream_bytes
        return FakeResponse(
            payload=payload,
            headers={
                "Content-Length": str(len(payload)),
                "Last-Modified": "Sun, 06 Dec 2026 12:00:00 GMT",
            },
        )

    monkeypatch.setattr(requests, "get", fake_get)

    manifest = run_bronze(checkout)
    by_id = {entry["source_id"]: entry for entry in manifest["sources"]}

    assert by_id["anm"]["status"] == "downloaded_diverged"
    assert by_id["anm"]["matches_reference_snapshot"] is False
    assert by_id["anm"]["sha256"] == upstream_hash
    assert by_id["ibge"]["status"] == "downloaded"
    assert by_id["ibge"]["matches_reference_snapshot"] is True
    assert by_id["ibge"]["source_last_modified"] == "Sun, 06 Dec 2026 12:00:00 GMT"

    # Reexecução preserva o snapshot divergente registrado sem novo download.
    monkeypatch.setattr(requests, "get", lambda *a, **kw: pytest.fail("Não deveria baixar de novo"))
    rerun = run_bronze(checkout)
    rerun_by_id = {entry["source_id"]: entry for entry in rerun["sources"]}
    assert rerun_by_id["anm"]["status"] == "reused_divergent_bronze"
    assert rerun_by_id["ibge"]["status"] == "reused_bronze"


@pytest.mark.parametrize(
    ("fake_resp", "error_pattern"),
    [
        (FakeResponse(b"", status_code=503), "Falha ao baixar"),
        (
            FakeResponse(b"parcial", headers={"Content-Length": "999"}, chunks=[b"parcial"]),
            "Download incompleto",
        ),
        (FakeResponse(b"", headers={"Content-Length": "0"}, chunks=[]), "Download vazio"),
    ],
)
def test_download_failures_cleanup_temp_files(checkout, monkeypatch, fake_resp, error_pattern):
    _write_test_sources(
        checkout,
        [
            {
                "id": "anm",
                "name": "ANM",
                "status": "approved",
                "dataset": "CFEM",
                "url": "https://example.invalid/cfem.csv",
                "resource": "cfem.csv",
            }
        ],
    )
    monkeypatch.setattr(requests, "get", lambda *a, **kw: fake_resp)

    with pytest.raises(RuntimeError, match=error_pattern):
        run_bronze(checkout)

    bronze_anm = checkout / "data" / "bronze" / "anm"
    assert not (bronze_anm / "cfem.csv").exists()
    assert not (bronze_anm / "cfem.csv.part").exists()


def test_download_timeout_raises_clear_error(checkout, monkeypatch):
    _write_test_sources(
        checkout,
        [
            {
                "id": "anm",
                "name": "ANM",
                "status": "approved",
                "dataset": "CFEM",
                "url": "https://example.invalid/cfem.csv",
                "resource": "cfem.csv",
            }
        ],
    )

    def raise_timeout(*args, **kwargs):
        raise requests.Timeout("tempo esgotado")

    monkeypatch.setattr(requests, "get", raise_timeout)
    with pytest.raises(RuntimeError, match="Falha ao baixar"):
        run_bronze(checkout)


def test_existing_bronze_mismatch_not_silently_overwritten(checkout):
    original = b"dados-corrompidos-ou-adulterados"
    expected_hash = hashlib.sha256(b"dados-esperados").hexdigest()
    _write_test_sources(
        checkout,
        [
            {
                "id": "anm",
                "name": "ANM",
                "status": "approved",
                "dataset": "CFEM",
                "url": "https://example.invalid/cfem.csv",
                "resource": "cfem.csv",
                "expected_sha256": expected_hash,
            }
        ],
    )
    target = checkout / "data" / "bronze" / "anm" / "cfem.csv"
    target.parent.mkdir(parents=True)
    target.write_bytes(original)

    with pytest.raises(RuntimeError, match="sobrescrita bloqueada"):
        run_bronze(checkout)

    assert target.read_bytes() == original


def test_cli_stage_bronze_with_local_cache(checkout):
    anm_bytes = b"ano,uf,valor\n2021,PA,10\n"
    ibge_bytes = b"PK\x03\x04zip"
    _write_test_sources(
        checkout,
        [
            {
                "id": "anm",
                "name": "ANM",
                "status": "approved",
                "dataset": "CFEM",
                "url": "https://example.invalid/cfem.csv",
                "resource": "cfem.csv",
                "expected_sha256": hashlib.sha256(anm_bytes).hexdigest(),
            },
            {
                "id": "ibge",
                "name": "IBGE",
                "status": "approved",
                "dataset": "PIB",
                "url": "https://example.invalid/pib.zip",
                "resource": "pib.zip",
                "expected_sha256": hashlib.sha256(ibge_bytes).hexdigest(),
            },
        ],
    )
    cache_dir = checkout / "data" / "metadata" / "local" / "mission_02"
    cache_dir.mkdir(parents=True)
    (cache_dir / "cfem.csv").write_bytes(anm_bytes)
    (cache_dir / "pib.zip").write_bytes(ibge_bytes)

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "mineracao_economia_para.pipeline",
            "--root",
            str(checkout),
            "--stage",
            "bronze",
        ],
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, result.stderr
    manifest_path = checkout / "data" / "metadata" / "bronze_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["stage"] == "bronze"
    assert len(manifest["sources"]) == 2
