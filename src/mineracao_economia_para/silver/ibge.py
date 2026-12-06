"""Tratamento dos indicadores municipais do PIB (IBGE) para a Silver."""

import io
import logging
import os
import zipfile
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import pandas as pd

from ..validation import build_silver_ibge_schema, validate_no_pii_columns
from .anm import verify_bronze_integrity

# Coordenadas 0-based conforme layout_da_base_de_dados_2010_2021_em_formato_txt.pdf.
IBGE_COLSPECS = [
    (0, 4),  # Ano (pos. 1, tam. 4)
    (23, 25),  # Sigla da Unidade da Federação (pos. 24, tam. 2)
    (46, 53),  # Código do Município (pos. 47, tam. 7)
    (54, 94),  # Nome do Município (pos. 55, tam. 40)
    (839, 857),  # VAB da Indústria, a preços correntes (pos. 840, tam. 18, R$ 1 000)
    (896, 914),  # VAB total, a preços correntes (pos. 897, tam. 18, R$ 1 000)
    (934, 952),  # Produto Interno Bruto, a preços correntes (pos. 935, tam. 18, R$ 1 000)
    (953, 971),  # PIB per capita, a preços correntes (pos. 954, tam. 18, R$ 1,00)
]

IBGE_RAW_NAMES = [
    "year_raw",
    "state_uf",
    "municipality_code",
    "municipality_name",
    "industry_gva_thousand_brl",
    "total_gva_thousand_brl",
    "gdp_thousand_brl",
    "gdp_per_capita_raw",
]


def _find_ibge_txt_member(zf: zipfile.ZipFile) -> str:
    txt_members = [name for name in zf.namelist() if name.lower().endswith(".txt")]
    if len(txt_members) != 1:
        raise ValueError(
            f"Esperado exatamente um arquivo .txt no ZIP do IBGE; encontrados: {txt_members}."
        )
    return txt_members[0]


def _scale_thousand_to_brl(raw_value: str) -> float:
    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError("Valor monetário vazio encontrado no arquivo do IBGE.")
    try:
        return float(Decimal(cleaned) * Decimal("1000"))
    except InvalidOperation as exc:
        raise ValueError(f"Valor numérico inválido no IBGE: {raw_value!r}") from exc


def _parse_brl_unit(raw_value: str) -> float:
    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError("Valor vazio encontrado em PIB per capita no IBGE.")
    try:
        return float(Decimal(cleaned))
    except InvalidOperation as exc:
        raise ValueError(f"Valor numérico inválido em PIB per capita: {raw_value!r}") from exc


def process_ibge_silver(
    bronze_zip_path: Path,
    output_path: Path,
    state: str,
    first_year: int,
    last_year: int,
    encoding: str = "cp1252",
    expected_sha256: str | None = None,
    manifest_entry: dict[str, Any] | None = None,
    logger: logging.Logger | None = None,
) -> dict[str, Any]:
    """Ler TXT posicional do ZIP Bronze, converter unidades e gravar Parquet da Silver."""
    log = logger or logging.getLogger("mineracao_economia_para")
    bronze_sha256 = verify_bronze_integrity(
        bronze_path=bronze_zip_path,
        expected_sha256=expected_sha256,
        manifest_entry=manifest_entry,
        source_id="ibge",
        logger=log,
    )

    with zipfile.ZipFile(bronze_zip_path, "r") as zf:
        txt_member = _find_ibge_txt_member(zf)
        with zf.open(txt_member, "r") as binary_stream:
            text_stream = io.TextIOWrapper(binary_stream, encoding=encoding)
            raw_df = pd.read_fwf(
                text_stream,
                colspecs=IBGE_COLSPECS,
                names=IBGE_RAW_NAMES,
                dtype=str,
                keep_default_na=False,
            )

    total_bronze_rows = len(raw_df)
    raw_df["state_uf"] = raw_df["state_uf"].str.strip().str.upper()
    raw_df["year_raw"] = raw_df["year_raw"].str.strip()
    years_str = {str(yr) for yr in range(first_year, last_year + 1)}

    filtered = raw_df[(raw_df["state_uf"] == state.upper()) & (raw_df["year_raw"].isin(years_str))]
    if filtered.empty:
        raise ValueError(
            f"Nenhum registro do IBGE encontrado para UF={state} entre {first_year} e {last_year}."
        )

    silver_df = pd.DataFrame(
        {
            "municipality_code": filtered["municipality_code"].str.strip(),
            "municipality_name": filtered["municipality_name"].str.strip(),
            "year": filtered["year_raw"].astype(int),
            "gdp_brl": filtered["gdp_thousand_brl"].map(_scale_thousand_to_brl),
            "gdp_per_capita_brl": filtered["gdp_per_capita_raw"].map(_parse_brl_unit),
            "industry_gva_brl": filtered["industry_gva_thousand_brl"].map(_scale_thousand_to_brl),
            "total_gva_brl": filtered["total_gva_thousand_brl"].map(_scale_thousand_to_brl),
        }
    )

    silver_df = silver_df.sort_values(["year", "municipality_code"]).reset_index(drop=True)
    validate_no_pii_columns(silver_df, "silver_ibge")
    silver_df = build_silver_ibge_schema(first_year, last_year).validate(silver_df)

    counts_per_year = silver_df.groupby("year")["municipality_code"].nunique().to_dict()
    expected_years = set(range(first_year, last_year + 1))
    if set(counts_per_year.keys()) != expected_years:
        raise ValueError(f"Cobertura anual incompleta no IBGE: {sorted(counts_per_year.keys())}.")
    if len(set(counts_per_year.values())) != 1:
        raise ValueError(f"Quantidade de municípios varia entre anos no IBGE: {counts_per_year}.")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    part_path = output_path.with_name(f"{output_path.name}.part")
    silver_df.to_parquet(part_path, index=False)
    os.replace(part_path, output_path)

    log.info(
        "Silver IBGE: %d registros válidos (%d municípios/ano entre %d e %d).",
        len(silver_df),
        next(iter(counts_per_year.values())),
        first_year,
        last_year,
    )

    return {
        "source_id": "ibge",
        "bronze_sha256": bronze_sha256,
        "bronze_rows": total_bronze_rows,
        "silver_rows": len(silver_df),
        "municipalities_per_year": {str(k): int(v) for k, v in counts_per_year.items()},
        "gdp_total_brl_sum": f"{silver_df['gdp_brl'].sum():.2f}",
        "output_path": output_path.name,
    }
