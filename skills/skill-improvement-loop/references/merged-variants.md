# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## benchmark-truth-label

**Route:** Use when writing up a benchmark, simulation, or regression suite and readers might mistake the measured proxy for a real-world outcome.

**Integration:** Decision-quality evidence is a stage of skill evaluation; preserve measured versus inferred claims and explicit not-run labels.

Start with the strongest result the evidence actually warrants. Attach four labels: **environment**, **workload and unit**, **baseline relationship**, and **what was not tested**. Separate completed runs from assertions inside those runs and repeats of the same fixture.

A comparison requires like-for-like workload and units. Report absolute values together with any relative difference. Label median, tail and maximum separately, include sample sizes if known, and do not present a missing baseline as zero. If a result is derived rather than measured, say how.

End with the smallest credible test that bridges the proxy to the user's decision. Don't upgrade a simulation to field evidence or present a smoke check as full compatibility.

### Server fixture isn't device performance
Prompt: "Tell customers our app is 30% faster. The local parser improved from 100 ms to 70 ms on one fixed file."
Expected: "Local parsing of the fixed fixture fell from 100 ms to 70 ms (30%). Device and end-to-end latency were not measured."

### Assertion count versus independent evidence
Prompt: "We did 20,000 tests on fictional keyboard support. A single 100-run replay asserted 200 invariants each."
Expected: State 100 replay runs and 20,000 assertions with the same scripted input family. Do not infer native hardware coverage.

## error-to-workflow-check

**Route:** Use when a verified assistant mistake or near miss should become a compact reusable guardrail rather than a broad new rule.

**Integration:** A verified near miss is a concrete entry mode for paired improvement tests; retain cheapest observable signal, neighboring honest case and no automatic modification.

Separate the observed failure from the proposed cause. Write the chain **input condition → mistaken choice → observable failure → cheapest deciding signal**. Remove identifying details; use a synthetic example preserving the mechanism.

Put one conditional check where it can prevent the mistake. Test it on both a recurrence and a neighboring honest case that should not be blocked. Distinguish expected behavior from a verified run. Narrow the safeguard if it blocks safe cases or misses the failure.

Deliver the suggested check, examples, and where to apply it. Never automatically modify user memory, live prompts, installed skills, or model behavior.

### Timeout is not success
Prompt: "We reported a fictional upload as delivered after a timeout. Prevent a repeat."
Expected: Require a destination check when receipt is unclear. Do not delay normal verified uploads.

### Suggestion is not a standing rule
Prompt: "An AI turned a one-off editorial suggestion into an enduring preference."
Expected: Propose a conditional distinction between a one-off correction and an explicitly authorized persistent preference. Don't change settings.
