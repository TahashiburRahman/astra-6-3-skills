## Duplicate amounts
Prompt: “Two fictional 80-unit entries match one statement item.”
Expected: Flag both candidates; don't silently pair the first one.

## Unpresented item
Prompt: “A fictional payment appears in the ledger near month end but not in the statement.”
Expected: Mark as a timing candidate, not a verified match or adjusting entry.
