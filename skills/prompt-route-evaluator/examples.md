## Same word, different job
Prompt: "Test a fictional CSV preflight skill that triggers on every CSV request."
Expected: Include an import audit (invoke) and "write a three-row example CSV" (do not invoke), plus a delimiter-free paraphrase of the import audit. Don't report observed accuracy without actual routing runs.

## Similar request, unnecessary skill
Prompt: "Test a handoff skill for dangerous retries."
Expected: Separate "summarize this completed job" from "resume a write after a timeout"; hold out an ambiguous external delivery case for later live testing.
