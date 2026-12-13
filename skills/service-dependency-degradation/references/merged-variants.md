# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## runtime-capability-negotiation

**Route:** Use when supporting optional platform features across different software environments.

**Integration:** Both follow detect/classify failure → choose degradation → verify; retain denied vs unavailable vs failed as a platform branch.

1. Model required versus optional capabilities and detect the feature rather than assuming OS or version implies support.
2. Separate unavailable, denied and temporarily failed states with distinct fallback behavior.
3. Return a capability matrix and examples with no false claims about supported devices.

### Example 1
Prompt: Camera unavailable on desktop
Expected: Offer a file input without repeated permission prompts.

### Example 2
Prompt: Native share denied
Expected: Keep copy and manual export available.
