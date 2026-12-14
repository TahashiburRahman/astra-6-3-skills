# Use Astra 6.3 Skills

There is no need to install the library if your current workflow already produces and verifies the right result. If you need a bundled local tool, [find the specific skill](START-HERE.md#work-with-files) and install its whole folder.

## One skill in Codex

Download or clone the repository. Copy the whole chosen folder from `skills/` into `.agents/skills/` in your own project. Keep its supporting examples, assets, and references together. Open the project in Codex and invoke the skill by name, for example `$minimum-diff-proof`.

## Plugin packs

From the repository root, build a theme or omit the name to build all 14 (13 themed plus the starter pack):

```sh
python tools/build_packs.py --out ./local-build astra-developer-workbench
```

Extract the archive to a separate plugin folder. The manifest is at the archive root. Follow the [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins) for local marketplace setup. The root checkout is the all-in-one bundle. Its existing plugin ID is `astra-skills-lab`; themed pack IDs are listed in [packs.json](../packs.json). Use only the packs you need.

### Install all 155 skills in Codex CLI

From a downloaded or cloned **source checkout** (not a themed pack ZIP), run:

```sh
codex plugin marketplace add .
codex plugin add astra-skills-lab@astra-lab-local
codex plugin list
```

Start a new Codex session after installation. The all-in-one install was checked with version 5.0.0 on Linux using Codex CLI 0.172.0-alpha.2 and a clean plugin configuration. That check confirms discovery, installation, and the presence of all 155 skill files; it does not verify model invocation or native Windows/macOS behavior.

## A regular chat

Share a link to the exact skill or paste its instructions. This is manual prompt use, not native plugin installation. [Native ChatGPT skill uploads](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) depend on workspace eligibility and settings.

The library is free and MIT-licensed. The AI host still applies its own access, tool, and quota rules.


## Claude Code and other hosts

If the host documents folder-based agent skills, copy only the selected skill folder, with its bundled references and assets, to that host's documented skill location. Do not copy Codex's `.agents/skills/` location or assume the root plugin manifest is portable. A regular chat can read or paste the entry text, but that does not install its resources. Native installation in Claude Code or another host was not tested for this release.

`packs.json` is a registry of pack membership, not a version manifest. `tools/build_packs.py` obtains the version from the repository's `VERSION`, so every generated archive uses the checked-out version (v5.0.0 in this release).
