"""Ponto de entrada da CLI para verificação e execução das camadas do pipeline."""

import argparse
import os
from collections.abc import Sequence
from pathlib import Path

from .bronze import run_bronze
from .common.logging import configure_logging
from .common.paths import check_directories, project_root
from .common.settings import load_settings
from .gold import run_gold
from .silver import run_silver


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true", help="Verificar a fundação.")
    group.add_argument(
        "--stage",
        choices=["bronze", "silver", "gold", "all"],
        help="Executar estágio do pipeline.",
    )
    parser.add_argument("--root", type=Path, default=project_root(), help="Raiz do checkout.")
    args = parser.parse_args(argv)

    try:
        logger = configure_logging(os.getenv("PROJECT_LOG_LEVEL", "INFO"))
        if args.check:
            settings = load_settings(args.root)
            check_directories(settings.paths)
            logger.info(
                "%s: fundação válida, %d diretórios e %d fontes configuradas. "
                "Bronze, Silver e Gold disponíveis.",
                settings.name,
                len(settings.paths),
                len(settings.source_ids),
            )
            return 0

        if args.stage in ("bronze", "all"):
            manifest = run_bronze(args.root, logger=logger)
            logger.info("Estágio Bronze concluído para %d fontes.", len(manifest["sources"]))

        if args.stage in ("silver", "all"):
            summary = run_silver(args.root, logger=logger)
            logger.info(
                "Estágio Silver concluído: ANM=%d linhas, IBGE=%d linhas.",
                summary["outputs"]["anm_cfem"]["silver_rows"],
                summary["outputs"]["ibge_pib_municipios"]["silver_rows"],
            )

        if args.stage in ("gold", "all"):
            gold_summary = run_gold(args.root, logger=logger)
            logger.info(
                "Estágio Gold concluído: %s com %d linhas.",
                gold_summary["table_name"],
                gold_summary["rows"],
            )
        return 0
    except (ValueError, OSError, RuntimeError) as exc:
        configure_logging("ERROR").error("Execução falhou: %s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
