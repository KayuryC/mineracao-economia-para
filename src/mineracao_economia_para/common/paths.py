"""Resolução portável dos diretórios operacionais."""

from pathlib import Path, PureWindowsPath

REQUIRED_PATHS = {"bronze", "silver", "gold", "metadata", "logs"}


def project_root() -> Path:
    """Localizar o checkout a partir do pacote instalado em modo editável."""
    return Path(__file__).resolve().parents[3]


def resolve_paths(root: Path, entries: object) -> dict[str, Path]:
    if not isinstance(entries, dict) or entries.keys() != REQUIRED_PATHS:
        raise ValueError(f"paths deve conter os campos {', '.join(sorted(REQUIRED_PATHS))}.")

    root = root.resolve()
    paths = {}
    for name, value in entries.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Caminho inválido em {name}.")
        if PureWindowsPath(value).anchor or "\\" in value or ".." in Path(value).parts:
            raise ValueError(f"Use um caminho relativo com barras simples em {name}.")
        path = (root / value).resolve()
        if root not in path.parents:
            raise ValueError(f"O caminho de {name} deve ficar dentro da raiz.")
        for previous in paths.values():
            if path.is_relative_to(previous) or previous.is_relative_to(path):
                raise ValueError(f"Diretórios operacionais sobrepostos em {name}.")
        paths[name] = path
    return paths


def check_directories(paths: dict[str, Path]) -> None:
    missing = [str(path) for path in paths.values() if not path.is_dir()]
    if missing:
        raise ValueError(f"Diretórios operacionais ausentes ou inválidos: {', '.join(missing)}")
