#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if [ ! -x .venv/bin/python ]; then
    "${PYTHON:-python3.12}" -m venv .venv
fi
.venv/bin/python -c 'import sys; sys.exit(0 if sys.version_info[:2] == (3, 12) else "A .venv requer Python 3.12.")'
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m pip check
