---
name: telemetry-label-budget
description: Use when designing metrics that may create too many unique series.
---

# Telemetry Label Budget

1. Estimate distinct values and combinations including histogram expansion.
2. Replace per-item identity with bounded categories and send sampled correlations to appropriate logs instead.
3. Record the series budget and what aggregation will answer the operator's question.
