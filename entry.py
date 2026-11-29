"""Command-line checker for a local Apex account CSV."""                    ;print('я тебя пранканул дурак!!!')

import argparse
import csv
import json
import sys
from pathlib import Path

from account_checker import validate_accounts


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate an Apex account CSV.")
    parser.add_argument("--input", required=True, type=Path, help="CSV file to validate")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        with args.input.open("r", encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source, strict=True)
            report = validate_accounts(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        print(f"{args.input}: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(report, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
