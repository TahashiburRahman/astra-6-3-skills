## Test failure that wasn't a test run
Prompt: "A fictional upgrade made CI red before collection finished."
Expected: Identify the missing dependency from the earlier log line and distinguish startup failure from a failed test.

## Cancellation cascade
Prompt: "Three fictional jobs went red."
Expected: Separate the compiler failure from downstream cancellations; target the compiler job first.
