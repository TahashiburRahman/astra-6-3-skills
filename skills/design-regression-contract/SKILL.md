---
name: design-regression-contract
description: Use when changing the look of an established interface without losing its visual hierarchy or functional affordances.
---

# Design Regression Contract

1. Identify the intended changes and three to five protected outcomes. For each invariant name the observable screen, state, viewport and fixture; avoid pixel-perfect rules unless explicitly required.
2. Separate hard invariants, tolerances, and approved exceptions. If a new style deliberately replaces an invariant, record that decision before updating the baseline.
3. Compare unchanged inputs before and after and list the evidence for each result. Do not relabel a failure as an intentional change after the fact. Missing baselines mean unverified, not passed.

For a requested first-screen polish patch, use the [rendered patch protocol](references/first-screen-patch.md) to prove the headline and primary control are clear and operable while the existing flow still works. Leave an audit-only request read-only.

For repeatable responsive checks on a trusted local fixture, the protocol includes an optional offline Chromium matrix runner in `scripts/ui_probe.py`. It reports hit targets, clipping, focus, and opaque-background contrast without editing the fixture.

If the helper refuses, state what it could not do. Ask before switching to a method that might rewrite unrelated content, and use a separate output.
