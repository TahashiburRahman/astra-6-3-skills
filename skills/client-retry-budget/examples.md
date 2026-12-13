## Example 1
Prompt: Read times out under a user deadline
Expected: Use bounded retries within remaining time.

## Example 2
Prompt: A create request has no idempotency guarantee
Expected: Do not automatically retry after an ambiguous outcome.
