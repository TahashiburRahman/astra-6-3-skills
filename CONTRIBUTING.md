# Contribute to Astra 6.3 Skills

1. Check the [catalog](CATALOG.md) for overlap. Explain what your proposal does that the closest existing skill doesn't.
2. Put concise instructions in `skills/<name>/SKILL.md` and include two or three fictional prompts with expected results in `examples.md`. Use local inputs, not credentials or private data.
3. Add a reproducible check for any script or demo. Run `python tools/check_cycle.py skills/<name>` (PyYAML required). Say what was checked and what was not.
4. For defensive security, keep the workflow limited to authorized review and remediation. Don't include probes, exploit reproduction, or offensive automation. Do not bundle unreviewed code. When redistribution is permitted, retain the full license and notice and document the pinned source.
5. For discovery and packaging, update the [catalog](CATALOG.md), category metadata, pack membership, and [skill history](docs/SKILL-HISTORY.md) together. Run `python tools/build_starter_picker.py` after catalog changes. See [Testing and QA](docs/TESTING.md) for the full checks.
6. Open a focused pull request with the expected benefit and evidence. For a model-quality or speed claim, use the same task and model without the skill as a reference. For a bundled helper, verify the artifact and explain the step it saves or the failure it prevents. A small improvement to an existing workflow is welcome; increasing the count is not a goal by itself.
