## Chain order
Prompt: "Preview changing fictional album file A to B and B to C."

```json
{"inventory":["A.jpg","B.jpg","notes.txt"],"moves":[["A.jpg","B.jpg"],["B.jpg","C.jpg"]]}
```

Expected: B→C first, then A→B; backward order has the inverse operations. Nothing is renamed by the planner.

## Unsafe staging
Prompt: "Swap fictional files A.txt and B.txt using my inventory."
Expected: The helper refuses the cycle. Explain that a separate plan with a verified, unused staging name would be required. Do not apply a guessed rename.

## A chain fails halfway on a changed folder
Fixture: Preview A.jpg→B.jpg and B.jpg→C.jpg on inventory A.jpg, B.jpg. In a separate authorized run B→C succeeded, then a new unrelated B appeared before A→B.
Expected: Stop without overwriting; ledger contains only B→C. Even its inverse C→B is now blocked by unrelated B, and full inverse must not run. Report A unchanged, original B at C subject to identity check, and pause for a new verified recovery plan.
