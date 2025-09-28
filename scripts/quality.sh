#!/usr/bin/env bash
set -euo pipefail
echo "Formatting..."
black . || true
isort . || true
echo "Running tests..."
pytest -q
