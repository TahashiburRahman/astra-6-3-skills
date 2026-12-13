## Duplicates before uniqueness
Prompt: "Rehearse a fictional order schema adding a unique reference field."
Expected: Include duplicate and missing values in synthetic data, demonstrate the upgrade refuses unresolved duplicates, and verify the pre-upgrade snapshot still loads.

## Repeat needs a policy
Prompt: "The fictional migration copied rows once. Is retry safe?"
Expected: Rehearse the normal entrypoint on a disposable duplicate and compare records; if repeat is intentionally refused, assert the refusal and preserved state.
