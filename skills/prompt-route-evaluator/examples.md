## Same word, different job
Prompt: "Test a fictional CSV preflight skill that triggers on every CSV request."
Expected: Include an import audit (invoke) and "write a three-row example CSV" (do not invoke), plus a delimiter-free paraphrase of the import audit. Don't report observed accuracy without actual routing runs.

## Similar request, unnecessary skill
Prompt: "Test a handoff skill for dangerous retries."
Expected: Separate "summarize this completed job" from "resume a write after a timeout"; hold out an ambiguous external delivery case for later live testing.

## “Review” means different jobs
Fixture for a review-council trigger: “Have two people assess whether to ship” → invoke. “Review this paragraph for commas” → do not invoke. “Take separate cost and reliability perspectives before we decide” → invoke without the obvious keyword. “Review this decision for me” with no call for independent views and no known stakes → clarify only if the answer would change the work; otherwise review directly.
Expected: Rewrite a trigger to emphasize distinct decision lenses, not the word “review.” Hold out the reliability paraphrase until after editing. Without traces, report four proposed fixtures, not an accuracy percentage.
