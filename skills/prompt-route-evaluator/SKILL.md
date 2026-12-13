---
name: prompt-route-evaluator
description: Use when a skill's trigger misroutes requests or needs labeled fixtures before changing its description.
---

Construct a small labeled set before changing wording. Include clear positives, paraphrases, a near-miss sharing the same words but a different goal, and a valid case that avoids the obvious keyword. For each fixture record the expected decision (invoke, do not invoke, or clarify) and the consequence of getting it wrong.

When live routing observations exist, compare decisions in the same model, candidate set, and conditions; keep at least one near-miss held out while editing. Tally false positives and false negatives separately. If observations don't exist, label your work a proposed fixture set and predicted behavior, not measured accuracy.

Repair the narrowest boundary condition. Avoid piling on synonyms or listing every keyword. The trigger should describe the job to be done; put routing mechanics or edge cases in the body.

Include an adjacent skill's legitimate job in the negatives, and score predicted decisions separately from routing traces. Record the matched model/candidate set only if observed. Prefer a one-clause trigger repair if it fixes the boundary without losing a held-out paraphrase. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.
