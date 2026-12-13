---
name: prompt-route-evaluator
description: Use when a skill fires on the wrong requests, misses valid requests, or needs a test set before its trigger description is changed.
---

Construct a small labeled set before changing wording. Include clear positives, paraphrases, a near-miss sharing the same words but a different goal, and a valid case that avoids the obvious keyword. For each fixture record the expected decision (invoke, do not invoke, or clarify) and the consequence of getting it wrong.

When live routing observations exist, compare decisions in the same model, candidate set, and conditions; keep at least one near-miss held out while editing. Tally false positives and false negatives separately. If observations don't exist, label your work a proposed fixture set and predicted behavior, not measured accuracy.

Repair the narrowest boundary condition. Avoid piling on synonyms or listing every keyword. The trigger should describe the job to be done; put routing mechanics or edge cases in the body.
