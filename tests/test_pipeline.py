import json
import os
import subprocess
import sys

import pytest


def run_check(cwd, *args, level="INFO"):
    return subprocess.run(
        [sys.executable, "-m", "mineracao_economia_para.pipeline", *args],
        cwd=cwd,
        env={**os.environ, "PROJECT_LOG_LEVEL": level, "PYTHONIOENCODING": "utf-8"},
        capture_output=True,
        encoding="utf-8",
        check=False,
    )


def test_installed_cli_from_another_directory(tmp_path):
    result = run_check(tmp_path, "--check")
    assert result.returncode == 0, result.stderr
    event = json.loads(result.stderr)
    assert event["level"] == "INFO"
    assert "Bronze e Silver disponíveis; Gold ainda não implementada" in event["message"]


@pytest.mark.parametrize("missing", ["data/bronze", "config/sources.yaml"])
def test_incomplete_checkout(checkout, missing):
    path = checkout / missing
    if path.is_dir():
        path.rmdir()
        path.touch()  # Um arquivo comum também é inválido como diretório.
    else:
        path.unlink()
    result = run_check(checkout, "--root", str(checkout), "--check")
    assert result.returncode == 1
    event = json.loads(result.stderr)
    assert event["level"] == "ERROR"
    assert str(path) in event["message"]


def test_invalid_log_level(checkout):
    result = run_check(checkout, "--check", "--root", str(checkout), level="UNKNOWN")
    assert result.returncode == 1
    assert "UNKNOWN" in json.loads(result.stderr)["message"]


def test_no_action_requested(checkout):
    assert run_check(checkout).returncode == 2
