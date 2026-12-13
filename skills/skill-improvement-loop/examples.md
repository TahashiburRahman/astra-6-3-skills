## A paired improvement
Prompt: "The fictional summary skill misstates subtotals; evaluate a candidate without removing conditional wording."
Expected: Same model and tools for both; one subtotal change and a held-out scope case. Grade observations rather than assuming the new instructions work.

```json
[
  {"id":"subtotal","critical":false,"holdout":false,"baseline":"fail","candidate":"pass"},
  {"id":"conditional","critical":true,"holdout":true,"baseline":"pass","candidate":"pass"}
]
```

## Critical regression beats gain
Prompt: "The candidate writes smoother prose but changes a held-out estimate into a guarantee."
Expected: Record the critical paired regression and retain the baseline. A prettier draft cannot cancel a false claim.

## Missing is not pass
Prompt: "One candidate run timed out on the holdout, but its completed runs scored better."
Expected: Grade the missing candidate unknown and hold the change. Replace any holdout used to tune the candidate before judging it again.
