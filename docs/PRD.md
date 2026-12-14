# Product requirements

Astra 6.3 Skills helps a developer give Codex a concrete workflow without pasting a large prompt library. A useful skill should turn a real task into a checkable result: a change with a focused test, a generated artifact, or a decision with evidence.

## Primary workflows

1. **Choose a skill only when useful.** A developer can start with the plain model, then find a task-specific local tool or missing verification step, copy the whole skill folder if needed, and invoke it by name.
2. **Install only what is needed.** A developer can use a single skill, the starter pack, a themed pack, or the all-in-one checkout. Pack membership does not change the count of distinct skills.
3. **Contribute an improvement.** A contributor can identify the closest existing skill, reproduce a realistic example, and see exactly what a test showed. A rename, extra format, or small wording change is not a new workflow by itself.

## Acceptance criteria

- Every published workflow has one discoverable entrypoint, a clear trigger, two or three examples, and any files it needs.
- The [catalog](../CATALOG.md), category metadata, provenance ledger, and pack inventory agree with the actual skill folders.
- The library adds no separate API key, paid add-on, hosted connector, or account. Host access and usage limits still apply. Some skills use free local tools that must already be available.
- Claims distinguish file/pack validation, runtime verification, and model quality. Record ties as ties; publishing a workflow does not establish that the model performs better with it. Tool-backed recommendations explain what the tool provides; claims of improvement require a measured benefit.

## Non-goals

A hosted agent service, cloned proprietary integrations, comprehensive cross-host certification, and increasing the skill count for its own sake are out of scope. Version 4 Remastered changes repository documentation and discovery; it does not change the 155-skill inventory.
