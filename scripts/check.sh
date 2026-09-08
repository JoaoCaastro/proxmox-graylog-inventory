#!/usr/bin/env bash

set -euo pipefail

echo
echo "========================================"
echo " Proxmox Graylog Sync - Quality Gate"
echo "========================================"
echo

echo "[1/6] Ruff lint"
ruff check .

echo
echo "[2/6] Ruff format"
ruff format --check .

echo
echo "[3/6] Mypy"
mypy src/ tests/

echo
echo "[4/6] Unit tests"
pytest -v \
  --cov=proxmox_graylog_sync \
  --cov-report=term-missing

echo
echo "[5/6] Bandit"
bandit -r src/

echo
echo "[6/6] Dependency audit"
pip-audit

echo
echo "========================================"
echo " All quality checks passed"
echo "========================================"
