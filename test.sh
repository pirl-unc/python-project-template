#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python -m pytest --cov=example_package --cov-report=term-missing tests "$@"
