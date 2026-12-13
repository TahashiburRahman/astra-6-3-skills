# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## measurement-resolution-check

**Route:** Use when checking if a reported difference is meaningful at the source precision.

**Integration:** Reporting increment is an input qualifier to numeric comparisons; preserve the difference between resolution and accuracy.

1. Record reporting increment, sampling method and whether the value is rounded or truncated.
2. Compare change to the resolution, without confusing resolution with accuracy or uncertainty.
3. Report exact source precision and highlight when intervals or additional observations are needed.

### Example 1
Prompt: Two prices rounded to whole units differ by one unit
Expected: Do not invent decimal precision.

### Example 2
Prompt: A one-minute timer reports a small speedup
Expected: Flag the measurement resolution as limiting interpretation.
