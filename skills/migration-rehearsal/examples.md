## Case 1

Prompt: Synthetic six-order copy backfills in two chunks; interruption occurs after first commits but before checkpoint.

Expected: Rerun yields six unique destination keys, no invalid references; repeat is stable or refuses without modification. Record interrupted-run evidence.

## Case 2

Prompt: Restore tool reports success but no previous-build read has run.

Expected: Restore unverified for rollback; check old reader plus nested IDs/refs on separate restored target.
