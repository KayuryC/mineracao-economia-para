"""Integração via DuckDB e modelagem da tabela Gold municipal_mining_economy."""

import json
import logging
import os
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from typing import Any

import duckdb
import pandas as pd

from ..common.paths import check_directories
from ..common.settings import load_settings, read_mapping
from ..validation import build_gold_schema, validate_no_pii_columns

GOLD_JOIN_SQL = """
SELECT
    ibge.municipality_code,
    ibge.municipality_name,
    ibge.year,
    anm.cfem_revenue_brl,
    ibge.gdp_brl,
    ibge.gdp_per_capita_brl,
    ibge.industry_gva_brl,
    ibge.total_gva_brl,
    CASE
        WHEN ibge.total_gva_brl > 0
            THEN (ibge.industry_gva_brl / ibge.total_gva_brl) * 100.0
        ELSE NULL
    END AS industry_share_pct
FROM read_parquet(?) AS ibge
LEFT JOIN read_parquet(?) AS anm
    ON ibge.municipality_code = anm.municipality_code
   AND ibge.year = anm.year
ORDER BY ibge.year, ibge.municipality_code
"""


def _validate_silver_inputs(
    ibge_df: pd.DataFrame,
    anm_df: pd.DataFrame,
) -> tuple[int, int]:
    if ibge_df.duplicated(subset=["municipality_code", "year"]).any():
        raise ValueError("Chave (municipality_code, year) duplicada na Silver IBGE.")
    if anm_df.duplicated(subset=["municipality_code", "year"]).any():
        raise ValueError("Chave (municipality_code, year) duplicada na Silver ANM.")

    ibge_keys = set(zip(ibge_df["municipality_code"], ibge_df["year"], strict=True))
    anm_keys = set(zip(anm_df["municipality_code"], anm_df["year"], strict=True))
    unmatched_anm = anm_keys - ibge_keys
    if unmatched_anm:
        raise ValueError(f"Registros da Silver ANM sem par no IBGE: {sorted(unmatched_anm)[:5]}.")
    if (ibge_df["total_gva_brl"] <= 0).any():
        raise ValueError("Denominador total_gva_brl <= 0 detectado na Silver IBGE.")

    return len(anm_keys), len(ibge_keys - anm_keys)


def run_gold(root: Path, logger: logging.Logger | None = None) -> dict[str, Any]:
    """Integrar Silver IBGE e Silver ANM via DuckDB e gerar municipal_mining_economy.parquet."""
    log = logger or logging.getLogger("mineracao_economia_para")
    root = root.resolve()
    settings = load_settings(root)
    check_directories(settings.paths)

    project = read_mapping(root / "config" / "project.yaml")
    research = project.get("research", {})
    first_year = int(research.get("first_year", 2018))
    last_year = int(research.get("last_year", 2021))
    table_name = str(research.get("main_gold_table", "municipal_mining_economy"))

    ibge_silver_path = settings.paths["silver"] / "ibge_pib_municipios.parquet"
    anm_silver_path = settings.paths["silver"] / "anm_cfem.parquet"
    for path in (ibge_silver_path, anm_silver_path):
        if not path.is_file():
            raise FileNotFoundError(
                f"Tabela Silver ausente: {path}. Execute --stage silver antes da Gold."
            )

    ibge_df = pd.read_parquet(ibge_silver_path)
    anm_df = pd.read_parquet(anm_silver_path)
    matched_expected, missing_expected = _validate_silver_inputs(ibge_df, anm_df)

    with duckdb.connect(":memory:") as conn:
        gold_df = conn.execute(
            GOLD_JOIN_SQL,
            [str(ibge_silver_path), str(anm_silver_path)],
        ).df()

    if len(gold_df) != len(ibge_df):
        raise RuntimeError(
            f"Cardinalidade alterada na Gold: {len(gold_df)} linhas != {len(ibge_df)} do IBGE."
        )

    validate_no_pii_columns(gold_df, table_name)
    gold_df = build_gold_schema(first_year, last_year).validate(gold_df)

    cfem_non_null = gold_df["cfem_revenue_brl"].dropna()
    cfem_null_count = int(gold_df["cfem_revenue_brl"].isna().sum())
    if len(cfem_non_null) != matched_expected or cfem_null_count != missing_expected:
        raise RuntimeError(
            "Cobertura divergente na Gold: "
            f"{len(cfem_non_null)} pareados / {cfem_null_count} nulos."
        )

    silver_cfem_dec = sum(Decimal(f"{v:.2f}") for v in anm_df["cfem_revenue_brl"])
    gold_cfem_dec = sum(Decimal(f"{v:.2f}") for v in cfem_non_null)
    if abs(gold_cfem_dec - silver_cfem_dec) > Decimal("0.01"):
        raise RuntimeError(
            "Divergência na reconciliação CFEM Gold vs Silver: "
            f"{gold_cfem_dec} != {silver_cfem_dec}."
        )

    gold_output_path = settings.paths["gold"] / f"{table_name}.parquet"
    gold_output_path.parent.mkdir(parents=True, exist_ok=True)
    part_path = gold_output_path.with_name(f"{gold_output_path.name}.part")
    gold_df.to_parquet(part_path, index=False)
    os.replace(part_path, gold_output_path)

    annual_coverage = []
    for yr, grp in gold_df.groupby("year", sort=True):
        with_cfem = int(grp["cfem_revenue_brl"].notna().sum())
        without_cfem = int(grp["cfem_revenue_brl"].isna().sum())
        annual_coverage.append(
            {
                "year": int(yr),
                "municipalities": int(len(grp)),
                "with_cfem": with_cfem,
                "without_cfem": without_cfem,
            }
        )

    gold_manifest = {
        "stage": "gold",
        "table_name": table_name,
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "output_path": gold_output_path.relative_to(root).as_posix(),
        "rows": int(len(gold_df)),
        "columns": list(gold_df.columns),
        "distinct_municipalities": int(gold_df["municipality_code"].nunique()),
        "cfem_matched_rows": int(len(cfem_non_null)),
        "cfem_missing_rows": cfem_null_count,
        "cfem_total_brl": f"{gold_cfem_dec:.2f}",
        "gdp_total_brl": f"{gold_df['gdp_brl'].sum():.2f}",
        "industry_share_pct_min": round(float(gold_df["industry_share_pct"].min()), 4),
        "industry_share_pct_max": round(float(gold_df["industry_share_pct"].max()), 4),
        "annual_coverage": annual_coverage,
    }
    manifest_path = settings.paths["metadata"] / "gold_manifest.json"
    manifest_tmp = manifest_path.with_name(f"{manifest_path.name}.part")
    manifest_tmp.write_text(
        json.dumps(gold_manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    os.replace(manifest_tmp, manifest_path)

    log.info(
        "Gold %s: %d registros (%d com CFEM, %d sem registro), CFEM total R$ %s.",
        table_name,
        len(gold_df),
        len(cfem_non_null),
        cfem_null_count,
        f"{gold_cfem_dec:.2f}",
    )
    return gold_manifest
