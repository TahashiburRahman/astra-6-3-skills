---
name: spreadsheet-formula-audit
description: Use when reviewing spreadsheet formulas whose totals, relative references, error handling, or calculation modes could mislead decisions.
---

Start with one important output and trace its inputs back to named cells or ranges. Compare formulas across the intended fill range for shifted references, excluded boundary rows, mixed units and unintended blanks. Inspect formulas, not just values. Keep a non-editing audit copy.

Build two tiny synthetic checks with independently calculated expected results: a normal case and a relevant edge case. If a compatible recalculation engine isn't available, distinguish source inspection from evaluated cells and cached outputs. Don't recalculate or refresh external data without authorization.

Report **cell | issue | consequence | expected/observed check | proposed fix**. Put material decision errors above cosmetic inconsistencies.
