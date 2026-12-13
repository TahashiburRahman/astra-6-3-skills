---
name: minimal-regression-case
description: Use when a functional software bug or incorrect output needs a small reproducible case and a regression test at the real entry point.
---

Start with **input, expected behavior and its authority, observed result, environment**. Keep a copy of the original case. Replace dependencies with small synthetic inputs one variable at a time; retain any timing, order or formatting that affects the outcome.

Before changing implementation, confirm the regression fails for the expected assertion, not because setup failed. If it flakes, record the observed frequency and control one factor per trial; don't hide it with a sleep or permanent retries. Change one cause at a time, then rerun the new case and a nearby baseline through the normal entry point. If the baseline cannot be run, distinguish code inspection from run evidence.

For security weaknesses use defensive review and safe invariant checks, not exploit reproduction. Keep sensitive data out of fixtures.
