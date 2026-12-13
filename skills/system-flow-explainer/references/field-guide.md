# System Flow Explainer field guide

## Decision rules
- If a step depends on an earlier action, mark it a demo jump or block it with an explanation; arbitrary scrubbing must not look like a valid production transition.
- If a system state cannot be shown visually without misrepresenting it, use a status line such as “queued; public version unchanged” with a brief explanation.
- If the visual fails or scripts are disabled, include a textual sequence that still answers the chosen question.

## Worked before/after
Fictional Meadow Pages: before, selecting Preview animates the draft alongside publication arrows and leaves users thinking it's live. After, Draft and Preview show public image A; only Publish changes it to B. Cancel returns to Draft with public A. Check selection order, keyboard activation and visible public version after each branch.

## Failure modes and anti-patterns
Don't encode the only state cue in color, use fake backend metrics as facts, or include a CDN in an offline deliverable.
