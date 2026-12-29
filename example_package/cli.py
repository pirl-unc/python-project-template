"""Command-line entry point for the example package."""

import argparse

from . import __version__, greeting


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("name", help="Name of the person to greet")
    args = parser.parse_args(argv)
    try:
        print(greeting(args.name))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
