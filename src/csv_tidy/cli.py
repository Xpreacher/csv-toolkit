"""Command-line interface for CSV Tidy."""

import argparse
import csv
from pathlib import Path
import sys

from .table import read_table, tidy_table


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check or tidy a CSV file")
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="validate a CSV file")
    check.add_argument("input", type=Path)
    clean = commands.add_parser("clean", help="trim cells into a new CSV file")
    clean.add_argument("input", type=Path)
    clean.add_argument("output", type=Path)
    clean.add_argument("--deduplicate", action="store_true")
    args = parser.parse_args(argv)
    try:
        with args.input.open(encoding="utf-8-sig", newline="") as source:
            rows = read_table(source)
        if args.command == "check":
            print(f"Valid CSV: {len(rows) - 1} data records, {len(rows[0])} columns")
        else:
            cleaned = tidy_table(rows, deduplicate=args.deduplicate)
            with args.output.open("x", encoding="utf-8", newline="") as destination:
                csv.writer(destination).writerows(cleaned)
            print(f"Wrote {len(cleaned) - 1} data records to {args.output}")
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0
