import hashlib
import json
import subprocess
import sys
import zipfile

import pandas as pd
import pytest
import yaml

from mineracao_economia_para.gold import run_gold
from mineracao_economia_para.validation import validate_no_pii_columns


def _write_silver_fixtures(
    checkout,
    ibge_rows: list[dict] | None = None,
    anm_rows: list[dict] | None = None,
) -> None:
    ibge_default = [
        {
            "municipality_code": "1501402",
            "municipality_name": "Belém",
            "year": 2018,
            "gdp_brl": 1000000.0,
            "gdp_per_capita_brl": 20000.0,
            "industry_gva_brl": 200000.0,
            "total_gva_brl": 800000.0,
        },
        {
            "municipality_code": "1505536",
            "municipality_name": "Parauapebas",
            "year": 2018,
            "gdp_brl": 2000000.0,
            "gdp_per_capita_brl": 80000.0,
            "industry_gva_brl": 1500000.0,
            "total_gva_brl": 1800000.0,
        },
    ]
    anm_default = [
        {
            "municipality_code": "1505536",
            "year": 2018,
            "cfem_revenue_brl": 500000.0,
        }
    ]
    pd.DataFrame(ibge_rows if ibge_rows is not None else ibge_default).to_parquet(
        checkout / "data" / "silver" / "ibge_pib_municipios.parquet",
        index=False,
    )
    anm_df = (
        pd.DataFrame(columns=["municipality_code", "year", "cfem_revenue_brl"])
        if anm_rows == []
        else pd.DataFrame(anm_rows if anm_rows is not None else anm_default)
    )
    anm_df.to_parquet(
        checkout / "data" / "silver" / "anm_cfem.parquet",
        index=False,
    )


def test_gold_left_join_preserves_nulls_and_computes_industry_share(checkout):
    _write_silver_fixtures(checkout)

    manifest = run_gold(checkout)

    gold_path = checkout / "data" / "gold" / "municipal_mining_economy.parquet"
    assert gold_path.is_file()
    gold_df = pd.read_parquet(gold_path)

    assert list(gold_df.columns) == [
        "municipality_code",
        "municipality_name",
        "year",
        "cfem_revenue_brl",
        "gdp_brl",
        "gdp_per_capita_brl",
        "industry_gva_brl",
        "total_gva_brl",
        "industry_share_pct",
    ]
    assert len(gold_df) == 2
    assert manifest["cfem_matched_rows"] == 1
    assert manifest["cfem_missing_rows"] == 1

    belem = gold_df[gold_df["municipality_code"] == "1501402"].iloc[0]
    assert pd.isna(belem["cfem_revenue_brl"])
    assert belem["industry_share_pct"] == pytest.approx(25.0)

    parauapebas = gold_df[gold_df["municipality_code"] == "1505536"].iloc[0]
    assert parauapebas["cfem_revenue_brl"] == pytest.approx(500000.0)
    assert parauapebas["industry_share_pct"] == pytest.approx((1500000.0 / 1800000.0) * 100.0)


def test_gold_rejects_duplicate_keys_and_zero_denominator(checkout):
    dup_ibge = [
        {
            "municipality_code": "1501402",
            "municipality_name": "Belém",
            "year": 2018,
            "gdp_brl": 100.0,
            "gdp_per_capita_brl": 10.0,
            "industry_gva_brl": 20.0,
            "total_gva_brl": 80.0,
        },
        {
            "municipality_code": "1501402",
            "municipality_name": "Belém",
            "year": 2018,
            "gdp_brl": 100.0,
            "gdp_per_capita_brl": 10.0,
            "industry_gva_brl": 20.0,
            "total_gva_brl": 80.0,
        },
    ]
    _write_silver_fixtures(checkout, ibge_rows=dup_ibge, anm_rows=[])
    with pytest.raises(ValueError, match="duplicada"):
        run_gold(checkout)

    zero_denom_ibge = [
        {
            "municipality_code": "1501402",
            "municipality_name": "Belém",
            "year": 2018,
            "gdp_brl": 100.0,
            "gdp_per_capita_brl": 10.0,
            "industry_gva_brl": 0.0,
            "total_gva_brl": 0.0,
        }
    ]
    _write_silver_fixtures(checkout, ibge_rows=zero_denom_ibge, anm_rows=[])
    with pytest.raises(ValueError, match="total_gva_brl <= 0"):
        run_gold(checkout)


def test_cli_stage_gold(checkout):
    _write_silver_fixtures(checkout)

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "mineracao_economia_para.pipeline",
            "--root",
            str(checkout),
            "--stage",
            "gold",
        ],
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, result.stderr
    manifest_path = checkout / "data" / "metadata" / "gold_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["stage"] == "gold"
    assert manifest["rows"] == 2


def test_validate_no_pii_columns_blocks_cpf_cnpj():
    df = pd.DataFrame([{"municipality_code": "1501402", "cpf_cnpj": "00000000000"}])
    with pytest.raises(ValueError, match="Colunas pessoais proibidas"):
        validate_no_pii_columns(df, "municipal_mining_economy")


def test_cli_stage_all_end_to_end(checkout):
    anm_bytes = (
        b'"Ano","M\xeas","Processo","AnoDoProcesso","Tipo_PF_PJ","CPF_CNPJ",'
        b'"Subst\xe2ncia","UF","CodigoMunicipio","Munic\xedpio",'
        b'"QuantidadeComercializada","UnidadeDeMedida","ValorRecolhido","DataCriacao"\n'
        b'"2018","1","1","2016","PJ","00000000000000","FERRO","PA","1505536",'
        b'"PARAUAPEBAS","10","t","1500,50","2018-01-01 00:00:00"\n'
    )
    ibge_lines = []
    for yr in ("2018", "2019", "2020", "2021"):
        buf = [" "] * 1256
        for pos, length, val, right in [
            (1, 4, yr, False),
            (24, 2, "PA", False),
            (47, 7, "1505536", False),
            (55, 40, "Parauapebas", False),
            (840, 18, "300.000", True),
            (897, 18, "400.000", True),
            (935, 18, "450.000", True),
            (954, 18, "25000.00", True),
        ]:
            start = pos - 1
            buf[start : start + length] = list(val.rjust(length) if right else val.ljust(length))
        ibge_lines.append("".join(buf))
    zip_path = checkout / "data" / "metadata" / "local" / "mission_02" / "pib.zip"
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w") as zf:
        zf.writestr("PIB.txt", ("\n".join(ibge_lines) + "\n").encode("cp1252"))
    ibge_bytes = zip_path.read_bytes()
    (zip_path.parent / "cfem.csv").write_bytes(anm_bytes)

    sources = [
        {
            "id": "anm",
            "name": "ANM",
            "status": "approved",
            "url": "https://example.invalid/cfem.csv",
            "resource": "cfem.csv",
            "encoding": "cp1252",
            "expected_sha256": hashlib.sha256(anm_bytes).hexdigest(),
        },
        {
            "id": "ibge",
            "name": "IBGE",
            "status": "approved",
            "url": "https://example.invalid/pib.zip",
            "resource": "pib.zip",
            "encoding": "cp1252",
            "expected_sha256": hashlib.sha256(ibge_bytes).hexdigest(),
        },
    ]
    (checkout / "config" / "sources.yaml").write_text(
        yaml.safe_dump({"sources": sources}, sort_keys=False),
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "mineracao_economia_para.pipeline",
            "--root",
            str(checkout),
            "--stage",
            "all",
        ],
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, result.stderr
    gold_df = pd.read_parquet(checkout / "data" / "gold" / "municipal_mining_economy.parquet")
    assert len(gold_df) == 4
    row_2018 = gold_df[gold_df["year"] == 2018].iloc[0]
    assert row_2018["cfem_revenue_brl"] == pytest.approx(1500.50)
    assert row_2018["industry_share_pct"] == pytest.approx(75.0)
    assert gold_df["cfem_revenue_brl"].isna().sum() == 3
