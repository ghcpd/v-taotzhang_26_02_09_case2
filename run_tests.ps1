# Requires PowerShell

# Create virtual environment if not exists
if (-Not (Test-Path -Path ".venv")) {
    python -m venv .venv
}

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run tests
$env:PYTHONPATH="src"; pytest -q
