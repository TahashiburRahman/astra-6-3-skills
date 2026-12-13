---
name: benchmark-truth-label
description: Use when writing up a benchmark, simulation, or regression suite and readers might mistake the measured proxy for a real-world outcome.
---

Start with the strongest result the evidence actually warrants. Attach four labels: **environment**, **workload and unit**, **baseline relationship**, and **what was not tested**. Separate completed runs from assertions inside those runs and repeats of the same fixture.

A comparison requires like-for-like workload and units. Report absolute values together with any relative difference. Label median, tail and maximum separately, include sample sizes if known, and do not present a missing baseline as zero. If a result is derived rather than measured, say how.

End with the smallest credible test that bridges the proxy to the user's decision. Don't upgrade a simulation to field evidence or present a smoke check as full compatibility.
