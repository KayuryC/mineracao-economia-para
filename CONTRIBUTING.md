# Como contribuir

Leia o [AGENTS.md](AGENTS.md), o [roadmap](ROADMAP.md), os requisitos e o relatório anterior. Confirme o escopo autorizado pelo PO e preserve alterações existentes. Desenvolva em uma branch de trabalho com mudanças focadas.

1. Instale o ambiente seguindo o [README](README.md). Edite código em `src/`, use identificadores em inglês e documente em português brasileiro.
2. Registre hipóteses operacionais antes de agir sobre dados. Para mudanças científicas, preserve versões e anexe evidências à decisão do PO.
3. Declare dependências diretas em `pyproject.toml`. Para atualizar a resolução em uma venv de manutenção com uv 0.13.13, execute na raiz `uv pip compile pyproject.toml --extra dev --universal --python .venv/bin/python --no-header --no-annotate --output-file constraints.txt --upgrade`. No Windows indique o executável da venv em Scripts. Revise as diferenças e valide a instalação limpa. Os arquivos requirements apenas selecionam os perfis de instalação.
4. Execute `make format` e `make check`. Verifique o diff, arquivos novos, metadados e tamanho dos artefatos.
5. Use Conventional Commits. Atualize changelog, roadmap, documentação e relatório conforme a missão. Abra a proposta com o modelo de pull request. O PO decide sobre alterações estratégicas e a próxima missão.

O projeto adota versionamento semântico, começando em 0.1.0. A aprovação de uma licença de software cabe ao PO.
