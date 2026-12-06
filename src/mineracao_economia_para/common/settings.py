"""Leitura e validação dos arquivos YAML da fundação."""

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from .paths import resolve_paths

VALID_SOURCE_STATUSES = {"candidate", "approved"}


@dataclass(frozen=True)
class Settings:
    name: str
    paths: dict[str, Path]
    source_ids: tuple[str, ...]


def read_mapping(path: Path) -> dict:
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ValueError(f"Falha ao ler {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"Mapeamento YAML esperado em {path}.")
    return value


def load_sources(root: Path) -> list[dict[str, Any]]:
    """Ler e validar a lista de fontes configuradas em config/sources.yaml."""
    sources = read_mapping(root / "config" / "sources.yaml").get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("sources.yaml requer uma lista de fontes configuradas.")
    seen: set[str] = set()
    validated: list[dict[str, Any]] = []
    for source in sources:
        if not isinstance(source, dict) or not all(
            isinstance(source.get(key), str) and source[key].strip() for key in ("id", "name")
        ):
            raise ValueError("Cada fonte requer id e name preenchidos.")
        if source.get("status") not in VALID_SOURCE_STATUSES:
            raise ValueError("Status de fonte inválido em sources.yaml.")
        if source["id"] in seen:
            raise ValueError(f"Identificador de fonte duplicado: {source['id']}")
        seen.add(source["id"])
        validated.append(source)
    return validated


def load_settings(root: Path) -> Settings:
    config = root / "config"
    project = read_mapping(config / "project.yaml")
    name = project.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("project.yaml requer um nome de projeto.")
    paths = resolve_paths(root, project.get("paths"))
    sources = load_sources(root)
    return Settings(name, paths, tuple(source["id"] for source in sources))
