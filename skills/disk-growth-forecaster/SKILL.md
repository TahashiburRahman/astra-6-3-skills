---
name: disk-growth-forecaster
description: Use when estimating temporary and final disk requirements for local batch work.
---

# Disk Growth Forecaster

1. Inventory cache, source, output, unpacked data and temporary files on each volume.
2. Estimate peak by phase, including concurrent workers and a reserve; keep unknown compression assumptions explicit.
3. Recommend batch sizing, safe pause and resumable output, never deletion of user data without approval.
