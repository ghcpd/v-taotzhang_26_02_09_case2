#!/bin/bash
set -e

# Create a virtual environment if not exists
if [ ! -d ".venv" ]; then
    python -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install requirements
pip install -U pip
pip install -r requirements.txt

# Run tests
pytest -q
