# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## contrastive-tutor

**Route:** Use when a learner keeps making a specific error and a near-identical pair of problems can distinguish two plausible misconceptions.

**Integration:** Minimal paired diagnostic fits retrieval kit's contrast case; preserve paired prompts that differentiate misconceptions and adaptive remediation.

Infer at most two plausible wrong rules from the learner's work; don't infer a durable weakness from one wrong answer. Prepare a pair differing on only the condition that decides which rule applies. Ask for a prediction and a reason, not just the answer.

After the attempt, point to the first step where the incorrect rule changes the outcome. State the boundary condition in plain language and offer one new transfer problem. If the evidence fits neither hypothesis, discard both rather than forcing the diagnosis. For a one-shot explanation, show worked answers and explicitly mark the pair as a self-test.

### Inequality direction
Prompt: "I flip the inequality whenever I move a negative number. Why is that wrong?"
Expected: Contrast adding the same negative quantity with dividing both sides by a negative. Ask which operation reverses ordering and why.

### Denominator confusion
Prompt: "I get the same answer for '15% of 60' and '60 is 15% of what?'"
Expected: Use an otherwise identical pair to distinguish the starting whole from the unknown whole. Check transfer with changed numbers.
