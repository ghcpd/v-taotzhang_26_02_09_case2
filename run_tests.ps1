# PowerShell script to run tests

if (-Not (Test-Path -Path .venv)) {
    python -m venv .venv
}

# Activate venv
.\.venv\Scripts\Activate.ps1

pip install -U pip
pip install -r requirements.txt

pytest -q
