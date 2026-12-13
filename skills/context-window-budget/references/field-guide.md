
# Field guide: context-window-budget

### Keep the proof that changes the next decision
Compress each kept claim into status, decisive observation, and reopening locator (revision/path:lines, test output ID, or timestamped artifact), not the full logs. Example: “Verified: tenant filter retains own rows (test output run-17); unresolved: old job lacks tenant field (fixtures/jobs.json:41 at abc123).” For a material contradiction, keep both observations and the smallest resolving check. Persist the checkpoint in an authorized task location before dropping a long working record.

### Measure like for like
If an exact tokenizer or comparable provider telemetry is available, record one counter for both versions, hold model and message framing fixed, and compare just the record being replaced (or two otherwise identical full payloads). Report what was counted, tokens before/after, and delta = before minus after; percent saved = delta divided by before × 100 when before > 0. Do not compare one pasted note with an entire billed request or mix input and cached/output counters. Without a verified token count, report words or bytes explicitly, or say unmeasured; a smaller note isn't proof of a reduced billed context.
