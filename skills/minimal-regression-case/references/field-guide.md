# Field guide: minimal-regression-case

Reduce by failure signature, not number of rows. A report misses 7 at Apr 30 23:59. Keep this row plus 11 at May 1 00:00 to retain both edges in the report timezone. Before: April returns 0 despite both rows loading; after: April returns 7 and May still includes 11. A red test caused by unreadable fixture is not evidence; an April 15 fixture that passes before the fix proves nothing. Avoid arbitrary sleep and snapshot refresh.
