# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## aggregate-invariant-tests

**Route:** Use when application counters or summary tables can diverge from underlying records.

**Integration:** An independent totals oracle and replay/reversal cases are a specialized invariant family.

1. State relationship and units between detail and aggregate records.
2. Specify replay, reversal and boundary cases using imaginary data.
3. Compare with separate reference calculation and include mismatch diagnostics.

### Example 1
Prompt: Same booking imported twice
Expected: Both detail and total count one.

### Example 2
Prompt: Reversal at month boundary
Expected: Apply documented period attribution and check both windows.

## test-matrix-pruner

**Route:** Use when reducing a software test matrix within a time budget without dropping known failures or important interactions.

**Integration:** Boundary and interaction coverage are choices in designing useful invariants; preserve the evidence for pruning and a coverage gap ledger.

List dimensions, invalid combinations, and required cases. Lock historically failing combinations, critical workflows, and any meaningful three-way interaction before pruning. Pair coverage is never a substitute for a known higher-order defect.

From valid cases, prioritize the one covering the most missing required pairs per measured minute; use equal cost if timing is unknown. Include relevant platforms and ordinary use cases before additional variation.

Return kept case IDs, deliberately omitted interactions, expected estimated runtime, and any conflict with the budget. Label estimates and don't report omitted or merely selected cases as passed.

### Known three-way defect
Prompt: "Cut fictional checkout tests to ten minutes."
Expected: Keep offline × expired session × retry when that combination failed before; prune redundant cases that add no required coverage.

### No cost evidence
Prompt: "Reduce fictional localization export tests but no runtimes were logged."
Expected: Use equal-cost planning, preserve the known Unicode case on Windows, and avoid claiming a measured time saving.
