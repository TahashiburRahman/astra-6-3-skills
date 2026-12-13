# Skill improvement loop field guide

### Create a fair pair
Pin the exact text revisions and keep instructions, input artifacts, tool permissions, and model conditions matched within each pair. Place an observed miss, a case already handled correctly, and a no-action case in the rubric. Set aside a separate untouched holdout; cases used to draft or repair the update are not holdouts.

### Decide before judging
Require a gain on the target criterion and no regression on protected behavior. Grade outputs blind where possible. A blocked tool call or timeout is unknown; it cannot prove equivalence. If reviewers disagree about a hard constraint, resolve with the actual output and rubric or hold the candidate.

### Anti-pattern
Do not tune repeatedly on the same holdout, add unrelated rewrites, or claim a live update from a dry run. Preserve the exact baseline locator for rollback.

### When editing the entrypoint: test routing separately
Draft a description with a recognizable task and a discriminating boundary, then put detailed technique behind a linked reference. Pin a candidate text revision. In a harness that actually chooses among skills, use matched prompts for (1) explicit fit, (2) plain-language paraphrase without the skill name, (3) confusable neighbor, and (4) no skill expected. Record expected route vs. observed selection before reading execution output. If only a keyword or metadata checker ran, label it static; it is not evidence that the model activated the skill. Test execution quality separately on matched baseline/candidate pairs.

### Version what the evidence covers
Record the old/new revision or content digest, which files changed, rubric/fixture revision, observed trigger and execution results, and rollback locator. Adoption requires a target gain without protected regressions; do not claim it installed or release it by changing live metadata without authorization. If the description missed a synonym on a holdout and informed another rewrite, retire that holdout.
