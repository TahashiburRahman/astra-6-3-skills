---
name: test-matrix-pruner
description: Use when reducing a software test matrix within a time budget without dropping known failures or important interactions.
---

List dimensions, invalid combinations, and required cases. Lock historically failing combinations, critical workflows, and any meaningful three-way interaction before pruning. Pair coverage is never a substitute for a known higher-order defect.

From valid cases, prioritize the one covering the most missing required pairs per measured minute; use equal cost if timing is unknown. Include relevant platforms and ordinary use cases before additional variation.

Return kept case IDs, deliberately omitted interactions, expected estimated runtime, and any conflict with the budget. Label estimates and don't report omitted or merely selected cases as passed.
