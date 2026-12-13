---
name: crosstab-audit
description: Use when comparing two pooled rates when differing subgroup mix could distort or reverse the comparison.
---

Fix comparison direction, observational unit, and aligned strata. Require successes and denominators for both groups. From this folder run `python scripts/audit.py INPUT.json`; script rejects zero denominators, repeated keys/strata, and impossible counts. Report pooled and stratum rates, target-weighted difference if justified, and unresolved gaps. Equal weights are illustrative; reversal is not causal evidence.

See [field guide](references/field-guide.md) for decision rules and failure modes.
