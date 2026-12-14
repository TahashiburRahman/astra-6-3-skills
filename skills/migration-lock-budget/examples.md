## Example 1
Prompt: Add a new nullable column then populate historical values
Expected: Separate schema change and bounded backfill.

## Example 2
Prompt: Daytime index rebuild has unknown lock duration
Expected: Flag for staging measurement and defer until a window is approved.
