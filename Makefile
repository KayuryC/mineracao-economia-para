VENV_PYTHON := .venv/bin/python

.PHONY: install test lint format check bronze silver gold pipeline notebook
install:
	sh scripts/bootstrap.sh

test:
	$(VENV_PYTHON) -m pytest

lint:
	$(VENV_PYTHON) -m ruff check .

format:
	$(VENV_PYTHON) -m ruff format .

check: lint
	$(VENV_PYTHON) -m pip check
	$(VENV_PYTHON) -m ruff format --check .
	$(VENV_PYTHON) -m pytest
	$(VENV_PYTHON) -m mineracao_economia_para.pipeline --check

bronze:
	$(VENV_PYTHON) -m mineracao_economia_para.pipeline --stage bronze

silver:
	$(VENV_PYTHON) -m mineracao_economia_para.pipeline --stage silver

gold:
	$(VENV_PYTHON) -m mineracao_economia_para.pipeline --stage gold

pipeline:
	$(VENV_PYTHON) -m mineracao_economia_para.pipeline --stage bronze
	$(VENV_PYTHON) -m mineracao_economia_para.pipeline --stage silver
	$(VENV_PYTHON) -m mineracao_economia_para.pipeline --stage gold

notebook:
	$(VENV_PYTHON) -m notebook notebooks/municipal_mining_economy.ipynb
