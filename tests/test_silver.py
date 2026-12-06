import hashlib
import json
import subprocess
import sys
import zipfile

import pandas as pd
import pytest
import yaml

from mineracao_economia_para.silver import run_silver


def _build_ibge_line(
    year: int,
    uf: str,
    code: str,
    name: str,
    industry_gva: str,
    total_gva: str,
    gdp: str,
    gdp_pc: str,
) -> str:
    buf = [" "] * 1256

    def put(pos_1based: int, length: int, text: str, right: bool = False) -> None:
        start = pos_1based - 1
        formatted = text.rjust(length) if right else text.ljust(length)
        buf[start : start + length] = list(formatted[:length])

    put(1, 4, str(year))
    put(24, 2, uf)
    put(47, 7, code)
    put(55, 40, name)
    put(840, 18, industry_gva, right=True)
    put(897, 18, total_gva, right=True)
    put(935, 18, gdp, right=True)
    put(954, 18, gdp_pc, right=True)
    return "".join(buf)


def _setup_synthetic_bronze(checkout, anm_rows: list[str], ibge_lines: list[str]) -> None:
    anm_header = (
        '"Ano","Mês","Processo","AnoDoProcesso","Tipo_PF_PJ","CPF_CNPJ",'
        '"Substância","UF","CodigoMunicipio","Município",'
        '"QuantidadeComercializada","UnidadeDeMedida","ValorRecolhido","DataCriacao"'
    )
    anm_csv = "\n".join([anm_header, *anm_rows]) + "\n"
    anm_bytes = anm_csv.encode("cp1252")
    anm_path = checkout / "data" / "bronze" / "anm" / "cfem.csv"
    anm_path.parent.mkdir(parents=True, exist_ok=True)
    anm_path.write_bytes(anm_bytes)

    ibge_txt_bytes = ("\n".join(ibge_lines) + "\n").encode("cp1252")
    ibge_zip_path = checkout / "data" / "bronze" / "ibge" / "pib.zip"
    ibge_zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ibge_zip_path, "w") as zf:
        zf.writestr("PIB_teste.txt", ibge_txt_bytes)
    ibge_bytes = ibge_zip_path.read_bytes()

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


def _sample_ibge_lines() -> list[str]:
    lines = []
    for yr in range(2018, 2022):
        lines.append(
            _build_ibge_line(
                yr, "PA", "1501402", "Belém", "100.500", "500.000", "600.000", "12000.50"
            )
        )
        lines.append(
            _build_ibge_line(
                yr, "PA", "1505536", "Parauapebas", "300.250", "400.000", "450.000", "25000.75"
            )
        )
    # Linha fora de UF/ano para validar filtragem
    lines.append(
        _build_ibge_line(2017, "PA", "1501402", "Belém", "90.000", "450.000", "540.000", "11000.00")
    )
    lines.append(_build_ibge_line(2021, "MG", "3106200", "Belo Horizonte", "1", "2", "3", "4.00"))
    return lines


def _anm_row(year: int, month: int, uf: str, code: str, mun: str, val: str) -> str:
    # Identificador fictício zerado, sem dados reais de pessoas ou empresas.
    return (
        f'"{year}","{month}","1","2016","PJ","00000000000000",'
        f'"FERRO","{uf}","{code}","{mun}","10","t","{val}","{year}-01-01 00:00:00"'
    )


def test_silver_filtering_scaling_aggregation_and_privacy(checkout):
    anm_rows = [
        _anm_row(2017, 1, "PA", "1501402", "BELÉM", "500,00"),
        _anm_row(2018, 1, "PA", "1505536", "PARAUAPEBAS", "1000,25"),
        _anm_row(2018, 2, "PA", "1505536", "PARAUAPEBAS", "1000,25"),
        _anm_row(2018, 3, "PA", "1505536", "PARAUAPEBAS", "250,50"),
        _anm_row(2021, 1, "MG", "3106200", "BELO HORIZONTE", "999,00"),
    ]
    _setup_synthetic_bronze(checkout, anm_rows, _sample_ibge_lines())

    summary = run_silver(checkout)

    anm_df = pd.read_parquet(checkout / "data" / "silver" / "anm_cfem.parquet")
    ibge_df = pd.read_parquet(checkout / "data" / "silver" / "ibge_pib_municipios.parquet")

    assert list(anm_df.columns) == ["municipality_code", "year", "cfem_revenue_brl"]
    assert "CPF_CNPJ" not in anm_df.columns
    assert len(anm_df) == 1
    assert anm_df.iloc[0]["municipality_code"] == "1505536"
    assert anm_df.iloc[0]["year"] == 2018
    # Preserva recolhimentos idênticos: 1000.25 + 1000.25 + 250.50 = 2251.00
    assert anm_df.iloc[0]["cfem_revenue_brl"] == pytest.approx(2251.00)
    assert summary["outputs"]["anm_cfem"]["filtered_total_brl"] == "2251.00"

    assert list(ibge_df.columns) == [
        "municipality_code",
        "municipality_name",
        "year",
        "gdp_brl",
        "gdp_per_capita_brl",
        "industry_gva_brl",
        "total_gva_brl",
    ]
    assert len(ibge_df) == 8
    belem_2018 = ibge_df[
        (ibge_df["municipality_code"] == "1501402") & (ibge_df["year"] == 2018)
    ].iloc[0]
    assert belem_2018["gdp_brl"] == pytest.approx(600000.0)
    assert belem_2018["industry_gva_brl"] == pytest.approx(100500.0)
    assert belem_2018["total_gva_brl"] == pytest.approx(500000.0)
    # PIB per capita não é multiplicado por 1.000
    assert belem_2018["gdp_per_capita_brl"] == pytest.approx(12000.50)


def test_silver_rejects_corrupted_bronze_checksum(checkout):
    anm_rows = [_anm_row(2018, 1, "PA", "1505536", "PARAUAPEBAS", "100,00")]
    _setup_synthetic_bronze(checkout, anm_rows, _sample_ibge_lines())
    (checkout / "data" / "bronze" / "anm" / "cfem.csv").write_bytes(b"corrompido")

    with pytest.raises(RuntimeError, match="Integridade da Bronze"):
        run_silver(checkout)


def test_silver_rejects_unmatched_anm_municipality_code(checkout):
    anm_rows = [_anm_row(2018, 1, "PA", "1599999", "INEXISTENTE", "100,00")]
    _setup_synthetic_bronze(checkout, anm_rows, _sample_ibge_lines())

    with pytest.raises(ValueError, match="sem correspondência no IBGE"):
        run_silver(checkout)


def test_cli_stage_silver(checkout):
    anm_rows = [_anm_row(2019, 1, "PA", "1505536", "PARAUAPEBAS", "50,00")]
    _setup_synthetic_bronze(checkout, anm_rows, _sample_ibge_lines())

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "mineracao_economia_para.pipeline",
            "--root",
            str(checkout),
            "--stage",
            "silver",
        ],
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, result.stderr
    manifest_path = checkout / "data" / "metadata" / "silver_manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["stage"] == "silver"
    assert manifest["outputs"]["anm_cfem"]["silver_rows"] == 1
    assert manifest["outputs"]["ibge_pib_municipios"]["silver_rows"] == 8
