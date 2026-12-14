# Repository architecture

The repository ships files that an AI host can load as instructions and, where supported, use with local tools. Git and plain files are the source of truth. There is no application process, database, web API, or bundled MCP service.

| Layer | Files | Responsibility |
| --- | --- | --- |
| Skill | `skills/<name>/SKILL.md`, `examples.md`, optional `references/`, `scripts/`, `assets/` | Trigger, task guidance, examples, and local resources. The folder name is the skill ID. |
| Discovery | [CATALOG.md](../CATALOG.md), [categories.json](../categories.json), [SKILL-HISTORY.md](SKILL-HISTORY.md), [skill-redirects.json](../skill-redirects.json) | Browse by task, record provenance, and look up older names. The offline finder searches the ledger against live folders. |
| Package | [plugin.json](../plugin.json), [VERSION](../VERSION), [packs.json](../packs.json), [local marketplace entry](../.agents/plugins/marketplace.json) | The root manifest describes the all-in-one checkout. The marketplace entry refers to that checkout. Pack definitions are explicit subsets, not copies of the skills. |
| Verification | [tools/](../tools/), [benchmarks/](../benchmarks/), [CI workflow](../.github/workflows/checks.yml) | Verify the source tree, package membership, bundled helpers, and measured behavior. Historical experiments do not become part of a pack. |

A workflow can be guidance-only or include a local helper. A prompt that quotes the instructions does not install the helper. The [start guide](START-HERE.md) prioritizes concrete tools and makes guidance optional.

## Build and execution boundaries

1. `tools/build_packs.py` reads pack membership and the repository version. It writes a root `plugin.json`, the license, and allowed files from the selected skill folders into each ZIP. ZIP member order and timestamps are fixed. Existing archives are not overwritten.
2. For a single skill, copy the entire folder; for plugin use, keep the manifest and the `skills/` directory together. Follow [Setup](INSTALL.md) for paths and installation.
3. The host decides which instructions and tools are available. Installing the library does not grant system access, connect accounts, or start an automation. Helpers must be invoked explicitly, can depend on local software, and should write to a separate output rather than overwriting input.

See [Security](../SECURITY.md) for handling untrusted inputs and [Testing](TESTING.md) for what these checks can and cannot prove.
