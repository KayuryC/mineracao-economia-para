"""Ponto de entrada para verificar a fundação do projeto."""

import argparse
import os
from collections.abc import Sequence
from pathlib import Path

from .common.logging import configure_logging
from .common.paths import check_directories, project_root
from .common.settings import load_settings


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", required=True, help="Verificar a fundação.")
    parser.add_argument("--root", type=Path, default=project_root(), help="Raiz do checkout.")
    args = parser.parse_args(argv)
    try:
        logger = configure_logging(os.getenv("PROJECT_LOG_LEVEL", "INFO"))
        settings = load_settings(args.root)
        check_directories(settings.paths)
    except (ValueError, OSError, RuntimeError) as exc:
        configure_logging("ERROR").error("Verificação falhou: %s", exc)
        return 1
    logger.info(
        "%s: fundação válida, %d diretórios e %d fontes candidatas. "
        "Bronze, Silver e Gold ainda não implementadas.",
        settings.name,
        len(settings.paths),
        len(settings.source_ids),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
