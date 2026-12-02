"""Command-line entry point for the development environment."""

import argparse
from importlib.metadata import version

from mapleintel.config import Settings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="MapleIntel economic data platform")
    parser.add_argument("--version", action="version", version=version("mapleintel"))
    parser.add_argument("--check", action="store_true", help="Validate configuration")
    args = parser.parse_args(argv)
    if not args.check:
        parser.print_help()
        return 0
    try:
        settings = Settings.from_env()
    except ValueError as exc:
        parser.error(str(exc))
    print("MapleIntel configuration OK")
    print(f"Data directory: {settings.data_dir}")
    print(f"Log level: {settings.log_level}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
