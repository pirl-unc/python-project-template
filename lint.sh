#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -m ruff check example_package tests
python -m ruff format --check example_package tests
python -m ty check --error-on-warning
