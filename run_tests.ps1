# One-click test runner for Snowflake client wrapper (Windows)
# Creates a virtual environment, installs dependencies, and runs tests

param()

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host "🧪 Snowflake Client Wrapper - Test Suite" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Check if Python is available
$PythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PythonCmd) {
    Write-Host "❌ Error: python not found. Please install Python 3.7+ and add it to PATH." -ForegroundColor Red
    exit 1
}

$PythonVersion = & python --version 2>&1
Write-Host "✅ Python found: $PythonVersion" -ForegroundColor Green

# Create virtual environment if it doesn't exist
$VenvDir = ".venv"
if (-not (Test-Path $VenvDir)) {
    Write-Host "📦 Creating virtual environment..." -ForegroundColor Yellow
    & python -m venv $VenvDir
} else {
    Write-Host "📦 Using existing virtual environment" -ForegroundColor Yellow
}

# Activate virtual environment
$VenvActivate = Join-Path -Path $VenvDir -ChildPath "Scripts" | Join-Path -ChildPath "Activate.ps1"
if (Test-Path $VenvActivate) {
    & $VenvActivate
} else {
    Write-Host "❌ Error: Could not activate virtual environment" -ForegroundColor Red
    exit 1
}

# Install dependencies
Write-Host "📥 Installing dependencies..." -ForegroundColor Yellow
pip install -q -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error: Failed to install dependencies" -ForegroundColor Red
    exit 1
}

# Run tests
Write-Host ""
Write-Host "🏃 Running tests..." -ForegroundColor Cyan
Write-Host "====================" -ForegroundColor Cyan
pytest -v test_snowflake_integration.py
$TestExitCode = $LASTEXITCODE

# Deactivate virtual environment
deactivate

Write-Host ""
if ($TestExitCode -eq 0) {
    Write-Host "✅ Test run complete! All tests passed." -ForegroundColor Green
} else {
    Write-Host "❌ Test run complete with failures (exit code: $TestExitCode)" -ForegroundColor Red
    exit $TestExitCode
}
