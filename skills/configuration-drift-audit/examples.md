## Type drift without exposing values
Prompt: "Compare the fictional demo service defaults to this redacted effective snapshot."

```json
{"expected":{"app":{"verbose":false,"retries":2}},"observed":{"app":{"verbose":"false"}},"paths":[["app","verbose"],["app","retries"]]}
```

Expected: `type-changed` for verbose; `missing-observed` for retries. Source remains unchanged.

## Wrong environment
Prompt: "Audit production drift; I only have the development config."
Expected: Review intent if helpful, but do not claim observed production state. Ask for a redacted snapshot of the intended fields.
