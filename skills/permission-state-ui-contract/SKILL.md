---
name: permission-state-ui-contract
description: Use when implementing application behavior around user consent for an optional local feature.
---

# Permission State Ui Contract

1. Map capability availability separately from consent and action outcome.
2. Trigger prompts only at a meaningful action, explain alternatives after denial and honor revocation immediately.
3. Define fallback, cleanup and telemetry boundaries without collecting sensitive payloads.
