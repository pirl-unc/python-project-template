# Python project template

A small installable library with a command-line interface, pytest tests, Ruff,
ty and a release script. Use Python 3.11 or newer.

## Try the example

```sh
python3 -m venv .venv
source .venv/bin/activate
./develop.sh
example-package Ada
example-package --version
./deploy.sh --build-only
```

The command prints `Hello, Ada!`. The build runs lint and tests and checks a fresh
wheel and source archive under `dist/`. It does not upload or tag anything.

## Start your project

1. Rename the `example_package/` directory and replace `example_package` in
   `pyproject.toml`, the shell scripts, tests and `AGENTS.md` with your import name.
2. Change the distribution name and console command `example-package` in
   `pyproject.toml`. Keep the original placeholder check in `deploy.sh`.
3. Replace the sample API, tests, description and this README. Update project URLs,
   authors and license information in `pyproject.toml`. Add runtime dependencies
   in `requirements.txt`. Set the initial version in the package's `version.py`.
4. Run `./develop.sh` in a fresh environment. Check the new command's `--help`
   and `--version` and run `./deploy.sh --build-only`. Install the wheel outside
   the checkout to check imports and the installed command.

## Release a derived project

Bump the version in every PR, including documentation changes. Check the build
and CI before merging. From a clean checkout of the merged commit, activate
the project's release environment, configure PyPI credentials and run
`./deploy.sh --publish`. It checks and uploads only the new distributions, then
pushes the corresponding version tag. Verify both files on PyPI and the tag on
GitHub. The unchanged example distribution cannot be published by this script.
