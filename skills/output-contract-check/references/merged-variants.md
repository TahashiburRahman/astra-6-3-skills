# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## cli-stream-contract

**Route:** Use when designing a command-line tool that users will automate.

**Integration:** Retain a CLI profile with stdout/stderr, exit status, partial files, and cancellation; these are receiver-entry-point checks.

1. Define stdout for requested data and stderr for logs; no progress decoration in machine output.
2. Document stable exit meanings and when partial results appear, and handle cancellation before finalizing files.
3. Return examples for interactive, piped and failed use with expected streams and exit behavior.

### Example 1
Prompt: Export command runs in CI
Expected: Emit only machine-readable output to stdout.

### Example 2
Prompt: Partial conversion fails
Expected: Report failures on stderr and set documented nonzero status.

## reproducible-demo-brief

**Route:** Use when preparing a demo that independent judges, teammates, or users should be able to reproduce without help from its maker.

**Integration:** The version-pinned replay is an artifact verification profile; keep setup, expected observations, and disclosure of simulated or unavailable environments.

Pin the exact artifact version, access path, environment, and starting state. Pick one primary claim and give a short replay that would confirm it. Include a lower-cost manual or local fallback for inaccessible runtimes. Use synthetic demo inputs and don't expose keys or private accounts.

Give the expected visible result and one failure or boundary case. Provide evidence for actions actually run, then list what the replay does not prove. Include a clear reset step, and avoid conflating polished screenshots with observed behavior.

Ask an independent reviewer to run the script when authorized; otherwise label it author-replayed or unverified. Don't promise access, device support, or performance you haven't verified.

### One claim, one repeatable action
Prompt: "Prepare a fictional plugin demo for judges. It detects when a crop cuts a badge."
Expected: Pin the version and give two synthetic cases: one protected crop fits and one fails. State whether the tester needs a plugin host or can run a local helper.

### Screenshot isn't a benchmark
Prompt: "Prepare an onboarding demo for a fictional app using only screenshots and release notes."
Expected: Use visuals to explain the flow but mark execution unverified. Add an independent replay path once a tested package exists.

## structured-export-contract

**Route:** Use when designing a stable downloadable data format for downstream use.

**Integration:** Make grain/nulls/versioning and Unicode/escaping round-trip a profile for the delivered structured export.

1. Define one row or record, field order or names, null markers, encoding and date or number conventions.
2. Document how version or metadata travels without contaminating structured records.
3. Provide round-trip examples with commas, embedded newlines, Unicode and missing values.

### Example 1
Prompt: A CSV note contains a newline
Expected: Quote according to the documented format and preserve content.

### Example 2
Prompt: A value is genuinely zero
Expected: Keep it distinct from absent data.
