---
name: feature-flag-retirement
description: Use when a temporary rollout feature flag outlives its purpose.
---

# Feature Flag Retirement

1. Identify permanent behavior and stale clients using the flag or its fallback.
2. Separate code reader removal from configuration cleanup so neither is removed prematurely.
3. Plan compatibility checks and revert criteria before proposing cleanup.
