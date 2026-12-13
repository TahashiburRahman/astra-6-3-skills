---
name: batch-resume-checkpoint
description: Use when designing crash-safe resume behavior for local file or data processing.
---

# Batch Resume Checkpoint

1. Define stable unit IDs and dependencies plus a destination each unit can verify independently.
2. Record success after durable output, not after starting or handing work to a worker.
3. On resume compare checkpoint with output receipts and quarantine incomplete temp outputs; never treat the last started unit as done.
