## Same gray, different jobs
Prompt: "Normalize gray colors in a fictional dashboard, where the same value serves border and muted text."
Expected: Separate those semantics even if the light-theme literals match, then verify the dark theme.

## Token with missing dark value
Prompt: "Check this fictional state token map."
Expected: Trace the alias through themes, flag the unresolved role and its consumer, and avoid assuming light-mode fallback is intentional.
