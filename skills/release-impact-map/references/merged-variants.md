# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## deploy-population-segmentation

**Route:** Use when planning a gradual software rollout to multiple client populations.

**Integration:** Cohort selection, parity, observation window and expansion/stop criteria instantiate the release verification plan.

1. Define stable cohort identity and exclude populations that cannot participate safely.
2. Use comparable telemetry and separate preexisting failure rates from rollout outcomes.
3. Plan expansion and stop gates with minimum observation windows and no unapproved release action.

### Example 1
Prompt: Preview a change to a small set of accounts
Expected: Keep cohort stable across sessions.

### Example 2
Prompt: Old clients cannot read new data
Expected: Exclude until compatibility is established.
