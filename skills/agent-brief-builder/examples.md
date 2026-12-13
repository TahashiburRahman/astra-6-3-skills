## Parallel workers with one writer
Prompt: "Create an agent to draft a fictional tutorial and another to verify the technical claims."
Expected: The writer owns the draft. The reviewer independently checks the supplied source and returns a claims checklist; the parent merges. Provide both prompts without provisioning an account.

## No subagent tooling
Prompt: "Create a free debug agent and a QA agent, but my tool only supports plain chat."
Expected: Produce two portable role briefs. Recommend sequential passes, state no independent agents were launched, and don't claim the tool removes usage limits.
