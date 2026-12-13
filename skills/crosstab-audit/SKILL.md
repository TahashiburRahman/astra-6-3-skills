---
name: crosstab-audit
description: Use when comparing pooled rates across two groups and a difference in subgroup mix could reverse the conclusion.
---

1. Require raw success counts and denominators for both groups on each comparable stratum. Fix the comparison direction and unit of observation; do not silently merge mismatched strata or repeated subjects.
2. With Python available, run `python scripts/audit.py INPUT.json` from this skill folder. See [example input](examples.md). The script shows exact pooled and per-stratum rates, an equal-weight standardized difference, and whether every stratum strictly points opposite the pooled comparison. It refuses zero denominators, repeated keys or strata, and impossible counts.
3. State the pooled answer and at least one stratum-level counterpoint. Do not relabel a pooled rate as a controlled comparison. The equal-weight standard is illustrative; if the decision has a real target population, use its weights and say where they came from.
4. If denominators are unavailable, report what can be compared and what is unresolved. A reversal warns about mixture; it does not identify a causal effect or quantify uncertainty.
