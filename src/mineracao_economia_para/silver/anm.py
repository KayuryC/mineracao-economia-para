"""Tratamento e agregação municipal anual da arrecadação CFEM (ANM) para a Silver."""

import json
import logging
import os
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any

import pandas as pd

from ..bronze import compute_sha256
from ..validation import build_silver_anm_schema, validate_no_pii_columns

ANM_REQUIRED_COLUMNS = ["Ano", "UF", "CodigoMunicipio", "Município", "ValorRecolhido"]


def parse_br_decimal(raw_value: str) -> Decimal:
    """Converter número decimal brasileiro (vírgula decimal) para Decimal exato."""
    cleaned = raw_value.strip()
    if not cleaned:
        raise ValueError("Valor monetário vazio encontrado em ValorRecolhido.")
    normalized = cleaned.replace(",", ".")
    try:
        return Decimal(normalized)
    except InvalidOperation as exc:
        raise ValueError(f"Valor monetário inválido em ValorRecolhido: {raw_value!r}") from exc


def verify_bronze_integrity(
    bronze_path: Path,
    expected_sha256: str | None,
    manifest_entry: dict[str, Any] | None,
    source_id: str,
    logger: logging.Logger,
) -> str:
    """Confirmar presença e checksum do snapshot Bronze antes de ler os dados."""
    if not bronze_path.is_file():
        raise FileNotFoundError(
            f"Arquivo Bronze ausente para '{source_id}': {bronze_path}. Execute --stage bronze."
        )
    observed_sha256, _ = compute_sha256(bronze_path)
    if expected_sha256 and observed_sha256 != expected_sha256:
        manifest_diverged = (
            manifest_entry is not None
            and manifest_entry.get("sha256") == observed_sha256
            and manifest_entry.get("matches_reference_snapshot") is False
        )
        if manifest_diverged:
            logger.warning(
                "Silver %s: lendo snapshot Bronze divergente da referência (sha256=%s).",
                source_id,
                observed_sha256,
            )
        else:
            raise RuntimeError(
                f"Integridade da Bronze '{source_id}' comprometida: "
                f"{observed_sha256} != {expected_sha256}."
            )
    return observed_sha256


def load_manifest_entries(manifest_path: Path) -> dict[str, dict[str, Any]]:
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


def process_anm_silver(
    bronze_path: Path,
    output_path: Path,
    state: str,
    first_year: int,
    last_year: int,
    encoding: str = "cp1252",
    expected_sha256: str | None = None,
    manifest_entry: dict[str, Any] | None = None,
    logger: logging.Logger | None = None,
) -> dict[str, Any]:
    """Filtrar, validar e agregar a CFEM do Pará (2018-2021) por município e ano."""
    log = logger or logging.getLogger("mineracao_economia_para")
    bronze_sha256 = verify_bronze_integrity(
        bronze_path=bronze_path,
        expected_sha256=expected_sha256,
        manifest_entry=manifest_entry,
        source_id="anm",
        logger=log,
    )

    # Lê apenas as colunas necessárias; CPF_CNPJ é descartado na leitura por privacidade.
    raw_df = pd.read_csv(
        bronze_path,
        encoding=encoding,
        sep=",",
        quotechar='"',
        usecols=ANM_REQUIRED_COLUMNS,
        dtype=str,
        keep_default_na=False,
    )
    total_bronze_rows = len(raw_df)

    raw_df["UF"] = raw_df["UF"].str.strip().str.upper()
    raw_df["Ano"] = raw_df["Ano"].str.strip()
    years_str = {str(yr) for yr in range(first_year, last_year + 1)}

    filtered = raw_df[(raw_df["UF"] == state.upper()) & (raw_df["Ano"].isin(years_str))].copy()
    if filtered.empty:
        raise ValueError(
            f"Nenhum registro da ANM encontrado para UF={state} entre {first_year} e {last_year}."
        )

    filtered["municipality_code"] = filtered["CodigoMunicipio"].str.strip()
    if not filtered["municipality_code"].str.fullmatch(r"\d{7}").all():
        raise ValueError("Códigos municipais inválidos detectados na ANM após filtragem.")
    if filtered["Município"].str.strip().eq("").any():
        raise ValueError("Nomes de municípios vazios detectados na ANM após filtragem.")

    filtered["year"] = filtered["Ano"].astype(int)
    filtered["valor_dec"] = filtered["ValorRecolhido"].map(parse_br_decimal)

    filtered_total_dec = sum(filtered["valor_dec"], Decimal("0"))
    negative_count = int((filtered["valor_dec"] < Decimal("0")).sum())
    zero_count = int((filtered["valor_dec"] == Decimal("0")).sum())

    # Preserva todas as linhas filtradas (DEC-009) e soma em Decimal antes de converter para float.
    grouped_rows = []
    for (mun_code, yr), group in filtered.groupby(["municipality_code", "year"], sort=True):
        revenue_dec = sum(group["valor_dec"], Decimal("0"))
        grouped_rows.append(
            {
                "municipality_code": mun_code,
                "year": int(yr),
                "cfem_revenue_brl": float(revenue_dec),
                "_revenue_dec": revenue_dec,
            }
        )

    agg_df = pd.DataFrame(grouped_rows)
    reconciled_total_dec = sum(agg_df["_revenue_dec"], Decimal("0"))
    if reconciled_total_dec != filtered_total_dec:
        raise RuntimeError(
            f"Falha na reconciliação monetária ANM: {reconciled_total_dec} != {filtered_total_dec}."
        )

    silver_df = agg_df[["municipality_code", "year", "cfem_revenue_brl"]].copy()
    validate_no_pii_columns(silver_df, "silver_anm")
    silver_df = build_silver_anm_schema(first_year, last_year).validate(silver_df)

    float_total_dec = sum(Decimal(f"{v:.2f}") for v in silver_df["cfem_revenue_brl"])
    float_diff = abs(float_total_dec - filtered_total_dec)
    if float_diff > Decimal("0.01"):
        raise RuntimeError(
            f"Perda de precisão excessiva na conversão para float64 na ANM: R$ {float_diff}."
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    part_path = output_path.with_name(f"{output_path.name}.part")
    silver_df.to_parquet(part_path, index=False)
    os.replace(part_path, output_path)

    log.info(
        "Silver ANM: %d linhas filtradas agregadas em %d município-anos (total R$ %s).",
        len(filtered),
        len(silver_df),
        f"{filtered_total_dec:.2f}",
    )

    return {
        "source_id": "anm",
        "bronze_sha256": bronze_sha256,
        "bronze_rows": total_bronze_rows,
        "filtered_rows": len(filtered),
        "silver_rows": len(silver_df),
        "distinct_municipalities": int(silver_df["municipality_code"].nunique()),
        "years": sorted(int(y) for y in silver_df["year"].unique()),
        "negative_values_count": negative_count,
        "zero_values_count": zero_count,
        "filtered_total_brl": str(filtered_total_dec),
        "silver_total_brl": f"{float_total_dec:.2f}",
        "output_path": output_path.name,
    }
