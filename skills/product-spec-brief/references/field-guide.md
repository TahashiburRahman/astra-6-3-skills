# Product Spec Brief field guide

## Decision rules
- If a requested interface is not necessary for the outcome, record it as a candidate and compare against a simpler route before committing.
- If work partly succeeds, define the recovery unit and stable identifier; verify a retry does not duplicate successful items.
- If an unresolved decision changes policy or data retention, label relevant acceptance criterion blocked instead of guessing.

## Worked before/after
Fictional dispatch brief: before “Build an analytics dashboard.” After “Active dispatcher can identify overdue unassigned orders from a filtered queue; analytics charts excluded.” Fixture: three orders (overdue unassigned, overdue assigned and not yet due); only the first appears. Proposed outcome measure: median time from opening queue to selecting correct order, compared with the current workflow.

## Failure modes and anti-patterns
Avoid “fast/intuitive” acceptance criteria, using page visits as outcome proof, or inventing a baseline from anecdotes.
