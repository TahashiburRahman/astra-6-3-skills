---
name: local-kpi-report-builder
description: Use when creating a static analysis brief from a supplied dataset instead of a connected warehouse.
---

# Local Kpi Report Builder

1. Define row grain, numerator, denominator, period and filters before aggregating each metric.
2. Use supplied local CSV or a documented calculation and include one tie-out to a source subtotal; omit metrics whose inputs are absent.
3. Return source filename, snapshot date, formulas, results and limitations. Label static outputs and avoid claiming live refresh.
