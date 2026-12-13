## Case 1

Prompt: Integration attempt 1 shows install exits 1 on lock mismatch, test skipped, missing XML.

Expected: Install is first actionable, XML downstream. Verify same revision, manager version and flags; don't claim hosted parity.

## Case 2

Prompt: Lint exits 2 on config syntax; Windows build exits 1 on missing SDK; deploy canceled.

Expected: Two independent blockers with separate next checks; deploy cancellation not a third cause.
