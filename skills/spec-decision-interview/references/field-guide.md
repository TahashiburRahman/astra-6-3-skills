# Spec Decision Interview field guide

## Decision rules
- If both choices produce the same observable behavior for the next stage, defer the question instead of interviewing about implementation preference.
- If requirements conflict, quote or identify both and ask which takes precedence on a concrete edge case.
- If guessing affects data loss, retention or user commitments, leave it open and progress on unaffected scope rather than selecting a silent default.

## Worked before/after
Fictional Moss Notes: before “Handle conflicts intelligently.” Ask: “When both people change the same paragraph offline, preserve both for review, or keep the most recent sync? I recommend preserving both because timestamp order can discard unsynced work.” After explicit selection, record example versions A/B and acceptance: both edits visible after reconnection, conflict marked, neither silently discarded.

## Failure modes and anti-patterns
Don't ask the user facts already in the supplied spec, merge unrelated policy questions, or confuse a recommendation with approval.
