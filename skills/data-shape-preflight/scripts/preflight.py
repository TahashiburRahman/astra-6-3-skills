"""Read-only CSV/TSV shape audit; emits counts and positions, not raw data."""
import argparse
import csv
import json
from pathlib import Path
import re
import unicodedata

DIALECTS = {"comma": ",", "tab": "\t", "semicolon": ";"}


def audit(source, delimiter):
    reader = csv.reader(source, delimiter=delimiter, strict=True)
    header = next(reader, None)
    if not header:
        raise ValueError("missing header")
    counts = {"records": 0, "columns": len(header), "bad_width_count": 0,
              "bad_width_first_10_records": [], "blank_header_positions": [],
              "duplicate_header_positions": [], "blank_cells_by_column": [0]*len(header),
              "leading_zero_cells_by_column": [0]*len(header)}
    seen = {}
    for pos, col in enumerate(header, 1):
        key = unicodedata.normalize("NFKC", col.strip()).casefold()
        if not key:
            counts["blank_header_positions"].append(pos)
        elif key in seen:
            counts["duplicate_header_positions"].append([seen[key], pos])
        else:
            seen[key] = pos
    for number, row in enumerate(reader, 2):
        counts["records"] += 1
        if len(row) != len(header):
            counts["bad_width_count"] += 1
            if len(counts["bad_width_first_10_records"]) < 10:
                counts["bad_width_first_10_records"].append(number)
            continue
        for i, cell in enumerate(row):
            if not cell.strip():
                counts["blank_cells_by_column"][i] += 1
            if re.fullmatch(r"0[0-9]+", cell.strip()):
                counts["leading_zero_cells_by_column"][i] += 1
    counts["rectangular_nonambiguous"] = not any(counts[k] for k in
        ("bad_width_count", "blank_header_positions", "duplicate_header_positions"))
    return counts


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", type=Path)
    p.add_argument("--delimiter", choices=DIALECTS, default="comma")
    args = p.parse_args()
    try:
        if not args.file.is_file():
            raise ValueError("expected a regular input file")
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            result = audit(source, DIALECTS[args.delimiter])
    except (OSError, UnicodeError, ValueError, csv.Error) as err:
        p.exit(2, f"Error: {type(err).__name__}; check input encoding and dialect\n")
    print(json.dumps(result, indent=2))
    return 0 if result["rectangular_nonambiguous"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
