---
name: ci-failure-triage
description: Use when supplied CI logs show a failed build or test and the goal is to find the first actionable cause without a hosted API.
---

Find the failing job, step, command, and exit code. Trace backward to the first actionable error within its job; separate downstream cancellations and retries. Quote only sanitized error lines and don't read unrelated logs or secrets.

Classify impact as code, dependency, environment, or infrastructure; label unconfirmed causes as hypotheses. Propose the smallest authorized local check and its expected result. A green local run doesn't prove hosted parity.

Return the cause if supported, a short evidence locator, and the next check or fix. Don't rerun remote jobs, change workflows, or deploy without authority.
