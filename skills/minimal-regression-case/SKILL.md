---
name: minimal-regression-case
description: Use when reducing a functional defect into a reproducible fixture and regression test.
---

Pin entry point, expected behavior and authority, observed result, and environment. Preserve original input separately; reduce one factor at a time with synthetic data. Prove the exact assertion fails after setup succeeds; then rerun it and a nearby baseline. Record flaky frequency and controls. For security work use defensive invariant checks only, never exploit reproduction.

See [field guide](references/field-guide.md) for decision rules and failure modes.
