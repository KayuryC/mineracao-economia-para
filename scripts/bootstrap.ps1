$ErrorActionPreference = "Stop"
Push-Location (Join-Path $PSScriptRoot "..")
try {
    $python = ".\.venv\Scripts\python.exe"
    if (!(Test-Path $python)) {
        py -3.12 -m venv .venv
        if ($LASTEXITCODE -ne 0) { throw "Falha ao criar a venv com Python 3.12." }
    }
    & $python -c "import sys; sys.exit(int(sys.version_info[:2] != (3, 12)))"
    if ($LASTEXITCODE -ne 0) { throw "A .venv requer Python 3.12." }
    & $python -m pip install -r requirements-dev.txt
    if ($LASTEXITCODE -ne 0) { throw "Falha ao instalar as dependências." }
    & $python -m pip check
    if ($LASTEXITCODE -ne 0) { throw "Dependências incompatíveis." }
} finally {
    Pop-Location
}
