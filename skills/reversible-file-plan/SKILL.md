---
name: reversible-file-plan
description: Use when previewing a one-folder bulk rename where collisions, order, or safe reversal matter.
---

Never rename live files just to test a plan. Take a current inventory of all immediate folder entries and draft an explicit `from` → `to` list. Exclude directories and symlinks from the moves; keep their names in the inventory as occupied. Run `python scripts/plan.py INPUT.json` from this skill folder, with the JSON described in [examples](examples.md).

The program is a portable, conservative dry run: it rejects case and Unicode collisions, unavailable sources, existing unrelated targets and rename cycles. On success it emits safe ordering for the supplied snapshot and a reverse sequence. Empty moves are permitted; nothing is applied. Case-only changes and swaps require a separate collision-checked staging design; never invent temporary names against a live folder without first checking they are free.

Before executing a separately authorized plan, verify the inventory is still current, use a filesystem operation that refuses to overwrite, and record each successful move. Only undo moves that actually ran, after checking their current file identity. Stop on the first unexpected failure.

Treat the inventory as a snapshot, not a guarantee. Confirm one-folder, regular-file scope and keep occupied non-file entries visible. If a separately authorized run partially completes, the executed ledger—not the full inverse preview—is the source of any recovery plan. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.
