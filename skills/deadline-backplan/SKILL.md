---
name: deadline-backplan
description: Use when a fixed deadline has prerequisite tasks, parallel work, or wait times and you need the latest safe start for each item.
---

Model work, waiting, and review as distinct tasks. Add shared-resource dependencies only where that resource cannot process both tasks at once. Convert each duration to elapsed minutes; if durations depend on working hours or calendars, handle those separately rather than treating a business day as 24 hours.

For a simple elapsed-time graph run `python scripts/plan.py INPUT.json` from this directory. It accepts a deadline and optional as-of timestamp with explicit UTC offsets, plus task IDs, durations, and prerequisites. It reports latest starts in UTC and the remaining margin to the earliest required start. See [examples](examples.md). No dates are guessed, no calendar actions are taken.

If margin is negative, identify the handoff on the longest path and one concrete cut, overlap, or deadline change. State assumptions. The calculated margin is not padding: insert extra time as an explicit task if the plan needs it.
