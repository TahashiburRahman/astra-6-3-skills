# Skill improvement loop field guide

### Create a fair pair
Pin the exact text revisions and keep instructions, input artifacts, tool permissions, and model conditions matched within each pair. Place an observed miss, a case already handled correctly, and a no-action case in the rubric. Set aside a separate untouched holdout; cases used to draft or repair the update are not holdouts.

### Decide before judging
Require a gain on the target criterion and no regression on protected behavior. Grade outputs blind where possible. A blocked tool call or timeout is unknown; it cannot prove equivalence. If reviewers disagree about a hard constraint, resolve with the actual output and rubric or hold the candidate.

### Anti-pattern
Do not tune repeatedly on the same holdout, add unrelated rewrites, or claim a live update from a dry run. Preserve the exact baseline locator for rollback.
