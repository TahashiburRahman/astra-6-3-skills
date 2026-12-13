---
name: data-shape-preflight
description: Use when receiving a CSV or TSV before an import, join, or analysis, especially if column names, row widths, or identifier preservation are uncertain.
---

Run `python scripts/preflight.py INPUT.csv` from this skill directory. Pass `--delimiter tab` for TSV or `--delimiter semicolon` for semicolon files instead of guessing. See [examples](examples.md). The script reads the file as UTF-8 with optional BOM and reports counts and the first 10 affected record numbers without printing header or cell values.

Treat a header collision, row-width mismatch, or CSV parse failure as a blocker to a lossless import. Treat leading-zero integer-like fields as a signal to preserve the original text until the schema is agreed. Empty cells are not zero. Record numbers are logical CSV records including the header, not physical line numbers.

Present the chosen delimiter, list the smallest needed fixes, and ask only about ambiguous fields that affect the result. Never auto-repair or send data elsewhere.
