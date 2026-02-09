#!/bin/bash
# One-click test runner for Snowflake client wrapper
# Creates a virtual environment, installs dependencies, and runs tests

set -e  # Exit on first error

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "🧪 Snowflake Client Wrapper - Test Suite"
echo "========================================"

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: python3 not found. Please install Python 3.7+ and try again."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Create virtual environment if it doesn't exist
VENV_DIR=".venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
else
    echo "📦 Using existing virtual environment"
fi

# Activate virtual environment
source "$VENV_DIR/bin/activate"

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q -r requirements.txt

# Run tests
echo ""
echo "🏃 Running tests..."
echo "===================="
pytest -v test_snowflake_integration.py

# Deactivate virtual environment
deactivate

echo ""
echo "✅ Test run complete!"
