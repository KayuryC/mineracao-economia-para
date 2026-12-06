from pathlib import Path

import pytest

from mineracao_economia_para.common.paths import check_directories, project_root, resolve_paths
from mineracao_economia_para.common.settings import load_settings


def test_checkout_layout():
    root = project_root()
    assert root == Path(__file__).resolve().parents[1]
    check_directories(load_settings(root).paths)
    for subdir in ("bronze", "silver", "gold", "validation", "common"):
        assert (root / "src" / "mineracao_economia_para" / subdir / "__init__.py").is_file()
    for directory in ("notebooks", "app", "scripts", ".github/workflows", "docs/requirements"):
        assert (root / directory).is_dir()


@pytest.mark.parametrize("path", ["../out", "/out", "C:/out", ".", "silver", "silver/sub"])
def test_unsafe_or_overlapping_path(tmp_path, path):
    entries = {key: key for key in ("silver", "bronze", "gold", "metadata", "logs")}
    entries["gold"] = path
    with pytest.raises(ValueError):
        resolve_paths(tmp_path, entries)
