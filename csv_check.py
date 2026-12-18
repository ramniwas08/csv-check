#!/usr/bin/env python3
"""Check a CSV for missing values, duplicate rows, and uneven column counts."""

import argparse
import csv
import sys
from pathlib import Path


def check_csv(path, delimiter=","):
    issues = 0
    seen = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, delimiter=delimiter, strict=True)
        header = next(rows, [])
        if not header or all(not name.strip() for name in header):
            print("Missing header.")
            return 1

        for row in rows:
            line = rows.line_num
            if len(row) != len(header):
                print(f"Line {line}: expected {len(header)} columns, got {len(row)}.")
                issues += 1
                continue

            missing = [
                name.strip() or f"column {index}"
                for index, (name, value) in enumerate(zip(header, row), start=1)
                if not value.strip()
            ]
            if missing:
                print(f"Line {line}: missing values in {', '.join(missing)}.")
                issues += 1

            key = tuple(row)
            if key in seen:
                print(f"Line {line}: duplicate of line {seen[key]}.")
                issues += 1
            else:
                seen[key] = line

    print(f"{issues} issue(s) found.")
    return int(issues > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 CSV file to check")
    parser.add_argument("--delimiter", default=",", help="single-character separator")
    args = parser.parse_args()
    if len(args.delimiter) != 1:
        parser.error("--delimiter must be one character.")
    try:
        return check_csv(args.file, args.delimiter)
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Could not read CSV: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
