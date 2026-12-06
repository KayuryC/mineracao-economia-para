"""Schemas Pandera e verificações de integridade para Silver e Gold."""

import pandas as pd
import pandera.pandas as pa

CODE_REGEX = r"^\d{7}$"


def build_silver_anm_schema(first_year: int, last_year: int) -> pa.DataFrameSchema:
    return pa.DataFrameSchema(
        columns={
            "municipality_code": pa.Column(
                str,
                checks=pa.Check.str_matches(CODE_REGEX),
                nullable=False,
                coerce=True,
            ),
            "year": pa.Column(
                int,
                checks=pa.Check.in_range(first_year, last_year),
                nullable=False,
                coerce=True,
            ),
            "cfem_revenue_brl": pa.Column(
                float,
                nullable=False,
                coerce=True,
            ),
        },
        unique=["municipality_code", "year"],
        strict=True,
        ordered=True,
    )


def build_silver_ibge_schema(first_year: int, last_year: int) -> pa.DataFrameSchema:
    return pa.DataFrameSchema(
        columns={
            "municipality_code": pa.Column(
                str,
                checks=pa.Check.str_matches(CODE_REGEX),
                nullable=False,
                coerce=True,
            ),
            "municipality_name": pa.Column(
                str,
                checks=pa.Check.str_length(min_value=1),
                nullable=False,
                coerce=True,
            ),
            "year": pa.Column(
                int,
                checks=pa.Check.in_range(first_year, last_year),
                nullable=False,
                coerce=True,
            ),
            "gdp_brl": pa.Column(float, nullable=False, coerce=True),
            "gdp_per_capita_brl": pa.Column(float, nullable=False, coerce=True),
            "industry_gva_brl": pa.Column(float, nullable=False, coerce=True),
            "total_gva_brl": pa.Column(
                float,
                checks=pa.Check.greater_than(0.0),
                nullable=False,
                coerce=True,
            ),
        },
        unique=["municipality_code", "year"],
        strict=True,
        ordered=True,
    )


def build_gold_schema(first_year: int, last_year: int) -> pa.DataFrameSchema:
    return pa.DataFrameSchema(
        columns={
            "municipality_code": pa.Column(
                str,
                checks=pa.Check.str_matches(CODE_REGEX),
                nullable=False,
                coerce=True,
            ),
            "municipality_name": pa.Column(
                str,
                checks=pa.Check.str_length(min_value=1),
                nullable=False,
                coerce=True,
            ),
            "year": pa.Column(
                int,
                checks=pa.Check.in_range(first_year, last_year),
                nullable=False,
                coerce=True,
            ),
            "cfem_revenue_brl": pa.Column(float, nullable=True, coerce=True),
            "gdp_brl": pa.Column(float, nullable=False, coerce=True),
            "gdp_per_capita_brl": pa.Column(float, nullable=False, coerce=True),
            "industry_gva_brl": pa.Column(float, nullable=False, coerce=True),
            "total_gva_brl": pa.Column(
                float,
                checks=pa.Check.greater_than(0.0),
                nullable=False,
                coerce=True,
            ),
            "industry_share_pct": pa.Column(
                float,
                checks=pa.Check.in_range(0.0, 100.0),
                nullable=False,
                coerce=True,
            ),
        },
        unique=["municipality_code", "year"],
        strict=True,
        ordered=True,
    )


def validate_no_pii_columns(df: pd.DataFrame, table_name: str) -> None:
    forbidden = {"cpf", "cnpj", "cpf_cnpj"}
    present = forbidden & {col.lower() for col in df.columns}
    if present:
        raise ValueError(
            f"Colunas pessoais proibidas detectadas em {table_name}: {sorted(present)}"
        )
