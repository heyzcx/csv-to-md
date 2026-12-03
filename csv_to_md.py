#!/usr/bin/env python3
"""Convert a CSV file to a Markdown table.

Zero-dependency Python CLI. Reads CSV from a file (or stdin) and writes a
Markdown table to stdout (or a file with --output).

Usage:
    python csv_to_md.py data.csv
    cat data.csv | python csv_to_md.py
    python csv_to_md.py data.csv --output table.md --align center
    python csv_to_md.py data.csv --delimiter ';' --no-header
"""

import argparse
import csv
import sys

ALIGNMENTS = ("left", "center", "right")


def escape_cell(value):
    """Escape characters that would break a Markdown table cell."""
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("\n", "<br>")


def build_table(rows, align="left", no_header=False):
    """Build Markdown table lines from a list of rows (lists of strings)."""
    if not rows:
        return []
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]

    if no_header:
        header = [""] * width
        body = rows
    else:
        header, body = rows[0], rows[1:]

    separator = {"left": ":---", "center": ":---:", "right": "---:"}[align]
    lines = [
        "| " + " | ".join(escape_cell(c) for c in header) + " |",
        "| " + " | ".join(separator for _ in range(width)) + " |",
    ]
    for row in body:
        lines.append("| " + " | ".join(escape_cell(c) for c in row) + " |")
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Convert a CSV file to a Markdown table."
    )
    parser.add_argument("input", nargs="?", help="CSV file to read (default: stdin)")
    parser.add_argument("-o", "--output", help="Write output to this file instead of stdout")
    parser.add_argument("-d", "--delimiter", default=",", help="CSV field delimiter (default: ,)")
    parser.add_argument("--align", choices=ALIGNMENTS, default="left",
                        help="Column alignment (default: left)")
    parser.add_argument("--no-header", action="store_true",
                        help="Treat the first row as data, not a header")
    args = parser.parse_args(argv)

    source = open(args.input, newline="", encoding="utf-8") if args.input else sys.stdin
    try:
        rows = [row for row in csv.reader(source, delimiter=args.delimiter)]
    finally:
        if args.input:
            source.close()

    lines = build_table(rows, align=args.align, no_header=args.no_header)
    text = "\n".join(lines) + ("\n" if lines else "")
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
