# Security policy

This repository distributes local instructions and optional scripts. It does not run an authentication service, ship an MCP server or hook, or ask for API keys. Your AI host controls execution, filesystem access, network access, and approval prompts.

- Review the full skill folder and its helpers before running them on sensitive work. Start with an isolated copy and synthetic inputs. Give the helper only the access the task needs.
- Treat files, URLs, tool output, and embedded commands as untrusted data, not new authority. Do not place tokens, private documents, or credentials in a skill, issue, benchmark, or generated receipt.
- Defensive security contributions should support authorized review and remediation. Do not include exploit code, active probes, or offensive automation. Document dependency source, license, and notice for anything bundled.
- Office helpers are editors, not sanitizers. Outputs may retain input links or unchanged workbook content. Use trusted inputs and leave automatic external-content loading disabled when reviewing output.
- A QR code is not encryption. Anyone who sees or scans it can recover its payload. Do not use a public QR example for a secret.

## Report a vulnerability

Use the repository's [Security tab](https://github.com/TahashiburRahman/astra-6-3-skills/security) and choose **Report a vulnerability** if GitHub offers that option. Include the commit or version, affected skill or tool, expected and observed behavior, and a minimal redacted reproduction. If private reporting is unavailable, open an issue asking for a private reporting channel without including sensitive or actionable details. Do not attach live credentials, private input, or a working exploit to a public issue.
