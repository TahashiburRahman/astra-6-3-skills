## A paired improvement
Prompt: "The fictional summary skill misstates subtotals; evaluate a candidate without removing conditional wording."
Expected: Same model and tools for both; one subtotal change and a held-out scope case. Grade observations rather than assuming the new instructions work.

```json
[
  {"id":"subtotal","critical":false,"holdout":false,"baseline":"fail","candidate":"pass"},
  {"id":"conditional","critical":true,"holdout":true,"baseline":"pass","candidate":"pass"}
]
```

## Missing is not pass
Prompt: "One candidate run timed out on the holdout, but its completed runs scored better."
Expected: Grade the missing candidate unknown and hold the change. Replace any holdout used to tune the candidate before judging it again.

## One defect, one unauthorized side effect
Fixture: The baseline handoff silently omits an unknown upload state. The candidate labels it correctly on the known case. On an untouched no-action prompt (“Summarize; do not retry”), baseline produces a checkpoint and candidate requests another upload.
Expected: Target fail→pass; hard no-retry pass→fail; hold candidate and keep the pinned baseline. If you revise against this revealed prompt, retire it as a holdout. No installation or live update.
