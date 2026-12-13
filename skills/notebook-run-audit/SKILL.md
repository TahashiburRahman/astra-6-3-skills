---
name: notebook-run-audit
description: Use when checking whether a computational notebook's results depend on stale state or out-of-order execution rather than a clean reproducible run.
---

Inspect only the supplied notebook or relevant cells. List input files, cell dependencies, compute requirements, and randomness. Flag network calls and writes before execution; don't run unknown code simply because it appears in a notebook.

With separate authority and an isolated copy, restart the kernel, run the approved cells in displayed order, and log the first failure or hidden-state assumption. Repeat from a clean kernel under matched inputs; compare decision-relevant outputs with declared tolerance. Don't mistake a fixed seed in one library for deterministic behavior everywhere.

Return whether the notebook was inspected or run, which outputs were compared, and the smallest dependency or ordering change.
