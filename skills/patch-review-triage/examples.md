## Changed report contract
Prompt: "Review a fictional patch that changes totals from decimal strings to numbers."
Expected: Check documented callers for the type contract and precision loss. Prioritize an observed compatibility break over naming suggestions.

## Duplicate notifications under ordinary retry
Prompt: "Review a fictional reminder handler that writes sent status after dispatch."
Expected: Identify a plausible repeat path, cite the ordering, and ask for an assertion around the ordinary worker retry. Mark it inferred unless exercised.
