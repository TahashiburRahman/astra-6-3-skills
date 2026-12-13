---
name: browser-flow-proof
description: Use when functionally verifying an authorized local web app in a browser, beyond checking layouts or reading source code.
---

Pick one critical outcome and a disposable synthetic starting fixture. Record the local origin, browser class, and expected observable result. Use an existing local browser test runner when available. Keep side-effectful interactions in a sandbox; no live payments, messages, remote sites, or vulnerability reproduction.

First exercise the normal route with meaningful assertions, not just clicks. Add one error or retry condition that should preserve state, then confirm reload or back behavior if persistence is part of the contract. Capture the first failed assertion and a minimal replay.

Report which browser, states, and assertions ran. Do not count static screenshots as backend success or emulation as an actual device test.

See the [field guide](references/field-guide.md) for reference-based actions, outcome proof, and flaky-run handling.
