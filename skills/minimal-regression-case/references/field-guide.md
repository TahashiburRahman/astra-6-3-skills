# Field guide: minimal-regression-case

Reduce by failure signature, not number of rows. A report misses 7 at Apr 30 23:59. Keep this row plus 11 at May 1 00:00 to retain both edges in the report timezone. Before: April returns 0 despite both rows loading; after: April returns 7 and May still includes 11. A red test caused by unreadable fixture is not evidence; an April 15 fixture that passes before the fix proves nothing. Avoid arbitrary sleep and snapshot refresh.

### Discriminate causes before reducing
Keep a short ledger: hypothesis, one controlled change, predicted observation if true, observed result. For the month-boundary case, first keep storage rows and month fixed and vary only the report timezone across the failing boundary; separately keep the timezone fixed and inspect whether both rows reach the query input. A row absent from the input points to ingestion or filtering before bucketing; a present row whose grouping follows the wrong boundary points to bucketing. Don't swap both variables in one run.

After narrowing, rerun the untouched reproducer and minimized fixture against the baseline; each must reach the intended assertion with the same recognizable failure. Keep a neighboring case whose output should stay unchanged after the fix. For intermittent behavior, report failures/attempts before and after under the same controls; a single green is not proof.
