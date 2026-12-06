from pathlib import Path
from shutil import copytree

import pytest

from mineracao_economia_para.common.paths import project_root


@pytest.fixture
def checkout(tmp_path: Path) -> Path:
    copytree(project_root() / "config", tmp_path / "config")
    for name in ("data/bronze", "data/silver", "data/gold", "data/metadata", "logs"):
        (tmp_path / name).mkdir(parents=True)
    return tmp_path
