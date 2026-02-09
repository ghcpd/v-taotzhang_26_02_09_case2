#!/usr/bin/env bash
set -e

# Create virtual environment if not exists
if [ ! -d ".venv" ]; then
    python -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
PYTHONPATH=src pytest -q
