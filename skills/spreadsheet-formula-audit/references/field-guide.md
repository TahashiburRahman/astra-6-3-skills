# Field guide: spreadsheet-formula-audit

A stable cached value does not certify the workbook. Distinguish a correct-looking result with a wrong dependency from a stale cache. Before: total B13 uses SUM(B2:B11), yielding 90, because B12 was appended after totals were built. After: include B12, whose value 35 raises total to 125; with empty B12 still expect 90. Avoid IFERROR(...,0) hiding bad source data; fix the range, not the displayed value.
