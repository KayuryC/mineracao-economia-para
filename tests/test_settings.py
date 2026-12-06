import pytest
import yaml

import mineracao_economia_para
from mineracao_economia_para.common.settings import load_settings


def test_package_and_configuration(checkout):
    assert mineracao_economia_para.__name__ == "mineracao_economia_para"
    settings = load_settings(checkout)
    assert settings.name == "Mineração e Economia Municipal no Pará"
    assert "anm" in settings.source_ids
    assert settings.paths["bronze"] == checkout / "data" / "bronze"


@pytest.mark.parametrize("document", ["[", "[]", "name: ''", "name: Teste\npaths: {}"])
def test_invalid_project_configuration(checkout, document):
    (checkout / "config/project.yaml").write_text(document, encoding="utf-8")
    with pytest.raises(ValueError):
        load_settings(checkout)


def test_duplicate_source(checkout):
    source = {"id": "sample", "name": "Exemplo de teste", "status": "candidate"}
    (checkout / "config/sources.yaml").write_text(
        yaml.safe_dump({"sources": [source, source]}), encoding="utf-8"
    )
    with pytest.raises(ValueError, match="duplicado"):
        load_settings(checkout)
