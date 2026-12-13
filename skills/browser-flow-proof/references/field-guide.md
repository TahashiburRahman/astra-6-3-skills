
# Field guide: browser-flow-proof

### Resolve controls from the current state
Take a fresh accessibility/DOM snapshot and use its control reference if the runner provides one. Otherwise prefer role plus accessible name, scoped to the relevant region (for example, the Save button in the synthetic Edit address dialog). Confirm uniqueness and visible/enabled state. After navigation, dialogs, or rerenders, refresh the snapshot before using references again. Don't replay stale references, use coordinates as proof, or pick the first ambiguous match; capture the ambiguity as the blocker.

### Separate interaction evidence from outcome evidence
For a local address edit, assert the fixture starts with the old address, edit it, and assert the committed value in the reopened local details view after reload. A toast alone proves feedback, not persistence. For a retry, assert the local rejection kept the draft, then trigger a successful local save and verify only one record changed via the local view or an authorized read-only fixture check.

### Preserve the first failure
Keep the route, fixture ID, control name, assertion, browser, and first failing trace or screenshot locator; redact private data. Wait for the expected state or test-runner assertion, not a fixed sleep. If a bounded retry is authorized and safe, reset the fixture and report attempts (e.g., fail then pass = flaky, not green). If you cannot reset a mutating flow, stop instead of replaying blindly.
