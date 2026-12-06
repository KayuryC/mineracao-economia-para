"""Orquestração e validação cruzada da camada Silver."""

import json
import logging
import os
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pandas as pd

from ..common.paths import check_directories
from ..common.settings import load_settings, load_sources, read_mapping
from .anm import load_manifest_entries, process_anm_silver
from .ibge import process_ibge_silver


def run_silver(root: Path, logger: logging.Logger | None = None) -> dict[str, Any]:
    """Executar transformação, validação e gravação Parquet das duas fontes na Silver."""
    log = logger or logging.getLogger("mineracao_economia_para")
    root = root.resolve()
    settings = load_settings(root)
    check_directories(settings.paths)

    project = read_mapping(root / "config" / "project.yaml")
    research = project.get("research", {})
    state = str(research.get("state", "PA"))
    first_year = int(research.get("first_year", 2018))
    last_year = int(research.get("last_year", 2021))

    sources_by_id = {source["id"]: source for source in load_sources(root)}
    manifest_entries = load_manifest_entries(settings.paths["metadata"] / "bronze_manifest.json")

    anm_cfg = sources_by_id["anm"]
    ibge_cfg = sources_by_id["ibge"]

    anm_bronze_path = settings.paths["bronze"] / "anm" / str(anm_cfg["resource"])
    ibge_bronze_path = settings.paths["bronze"] / "ibge" / str(ibge_cfg["resource"])

    anm_silver_path = settings.paths["silver"] / "anm_cfem.parquet"
    ibge_silver_path = settings.paths["silver"] / "ibge_pib_municipios.parquet"

    anm_summary = process_anm_silver(
        bronze_path=anm_bronze_path,
        output_path=anm_silver_path,
        state=state,
        first_year=first_year,
        last_year=last_year,
        encoding=str(anm_cfg.get("encoding", "cp1252")),
        expected_sha256=anm_cfg.get("expected_sha256"),
        manifest_entry=manifest_entries.get("anm"),
        logger=log,
    )
    ibge_summary = process_ibge_silver(
        bronze_zip_path=ibge_bronze_path,
        output_path=ibge_silver_path,
        state=state,
        first_year=first_year,
        last_year=last_year,
        encoding=str(ibge_cfg.get("encoding", "cp1252")),
        expected_sha256=ibge_cfg.get("expected_sha256"),
        manifest_entry=manifest_entries.get("ibge"),
        logger=log,
    )

    # Verificar compatibilidade territorial: todos os pares (município, ano) da ANM existem no IBGE.
    anm_df = pd.read_parquet(anm_silver_path)
    ibge_df = pd.read_parquet(ibge_silver_path)
    anm_keys = set(zip(anm_df["municipality_code"], anm_df["year"], strict=True))
    ibge_keys = set(zip(ibge_df["municipality_code"], ibge_df["year"], strict=True))
    unmatched_anm = anm_keys - ibge_keys
    if unmatched_anm:
        raise ValueError(
            f"Registros da ANM sem correspondência no IBGE: {sorted(unmatched_anm)[:5]}."
        )

    silver_manifest = {
        "stage": "silver",
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "scope": {"state": state, "first_year": first_year, "last_year": last_year},
        "territorial_compatibility": {
            "anm_keys": len(anm_keys),
            "ibge_keys": len(ibge_keys),
            "unmatched_anm_keys": len(unmatched_anm),
            "ibge_without_cfem_keys": len(ibge_keys - anm_keys),
        },
        "outputs": {
            "anm_cfem": anm_summary,
            "ibge_pib_municipios": ibge_summary,
        },
    }
    manifest_path = settings.paths["metadata"] / "silver_manifest.json"
    manifest_tmp = manifest_path.with_name(f"{manifest_path.name}.part")
    manifest_tmp.write_text(
        json.dumps(silver_manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    os.replace(manifest_tmp, manifest_path)
    return silver_manifest


__all__ = ["process_anm_silver", "process_ibge_silver", "run_silver"]
