# Troubleshooting

| Symptom | Check first |
| --- | --- |
| Astra already solves the task | Skip the skill unless you need its local tool or a specific missing check. See [Start here](START-HERE.md). |
| Codex cannot find a skill | Check the active project and look for `.agents/skills/<name>/SKILL.md`. Copy the whole folder, not just `SKILL.md`. Use the exact skill name or check [retired names](SKILL-REDIRECTS.md). |
| The pack is not installed | Building a ZIP does not install it. Extract it, check for a root `plugin.json` and `skills/`, then use the local setup path in [Setup](INSTALL.md). Do not point the installer at a parent directory that only contains ZIPs. |
| The builder says the archive exists | Choose a new output directory. The pack builder does not overwrite existing archives. |
| A maintainer check cannot import `yaml` | Install the pinned PyYAML in the Python environment running `tools/check_cycle.py`. See [Testing](TESTING.md). |
| A helper refuses input | Read the skill's supported formats and re-run a synthetic example. Keep the original unchanged. Do not force an unsupported format through the helper or treat a refusal as a completed change. |
| Chat can read the skill but cannot make the file | Reading guidance in chat is not native installation. Confirm the host offers the local tool or file permissions the task requires. |

If the problem persists, include the version, skill ID, exact error, expected output, and a minimal fictional reproduction in a public issue. Use [Security](../SECURITY.md) instead if the problem exposes sensitive data or creates an unsafe action.
