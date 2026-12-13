# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## transaction-retry-contract

**Route:** Use when database contention can restart a unit of work.

**Integration:** Whole transaction retry is a layer of safe repeated-write design; preserve aborted-attempt and external-side-effect assertions.

1. Map transaction scope and application effects beyond the database.
2. Classify documented retryable failures and require bounded retries around the whole unit.
3. Specify assertions for committed state and effects after one aborted attempt.

### Example 1
Prompt: Task claim retries after contention
Expected: One committed claim and one durable notification intent.

### Example 2
Prompt: Validation failure repeats
Expected: Stop retrying and show original reason.
