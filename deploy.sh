#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if [[ $# -ne 1 || ( "$1" != --build-only && "$1" != --publish ) ]]; then
    echo "Usage: ./deploy.sh --build-only | --publish" >&2
    exit 2
fi

if [[ "$1" == --publish ]]; then
    python - <<'PY'
import re
import tomllib
from pathlib import Path

name = tomllib.loads(Path("pyproject.toml").read_text())["project"]["name"]
if re.sub(r"[-_.]+", "-", name.lower()) == "example-package":
    raise SystemExit("Rename the example distribution before publishing.")
PY
fi

./lint.sh
./test.sh
mkdir -p dist
out=$(mktemp -d dist/release.XXXXXXXX)
python -m build --outdir "$out"
python -m twine check "$out"/*.whl "$out"/*.tar.gz
echo "Checked distributions in $out"

if [[ "$1" == --publish ]]; then
    version=$(python -c 'from example_package import __version__; print(__version__)')
    python -m twine upload "$out"/*.whl "$out"/*.tar.gz
    git tag -a "v$version" -m "Release v$version"
    git push origin "refs/tags/v$version"
fi
