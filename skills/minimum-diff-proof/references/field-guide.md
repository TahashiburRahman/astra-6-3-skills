# Field guide: minimum-diff-proof

Choose scope by callers, not lines. A one-line shared formatter change can be wider than a caller-local adapter. Before: dashboard and CSV both show blank owner. After: dashboard shows Unassigned but CSV still emits an empty cell, and both preserve real names. A passing helper unit test does not cover two materially different output paths. Avoid unrelated normalization and whole-file formatting.
