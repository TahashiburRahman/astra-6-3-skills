# Field guide: minimum-diff-proof

Choose scope by callers, not lines. A one-line shared formatter change can be wider than a caller-local adapter. Before: dashboard and CSV both show blank owner. After: dashboard shows Unassigned but CSV still emits an empty cell, and both preserve real names. A passing helper unit test does not cover two materially different output paths. Avoid unrelated normalization and whole-file formatting.

### Before the first edit: choose the seam and a stop gate
Write three lines: target input → expected changed result; closest shared-seam neighbor → unchanged result; assumption → a read or small test that settles it. Prefer a seam already upstream of the divergent outcomes and downstream of shared validation. Capture the target and neighbor at the same public entry point before editing. If the target already meets the contract, stop and report no patch. If the baseline cannot run, say why; don't label a source-only prediction a red result.

After the patch, rerun the same checks. Expand only if evidence shows another caller shares the defect or the local seam would bypass validation. If protected behavior moves, stop and narrow/revert your own change before proposing any expanded scope. An existing supported behavior is not a cleanup opportunity.
