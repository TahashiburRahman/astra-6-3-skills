## Case 1

Prompt: Review a partial-update patch that defaults omitted nickname to empty; omission must preserve it.

Expected: Merge-relevant finding at assignment; name-only update erases Bee. Test name-only and explicit clear separately.

## Case 2

Prompt: Changed behavior depends on enablePreview, but supplied environment configs omit it.

Expected: Explain conditional impact and locate missing rollout evidence; do not claim confirmed current behavior.
