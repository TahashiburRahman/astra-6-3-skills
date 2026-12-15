# Install Astra 6.0.1

**Developed by Tahashibur Rahman.**

**[Download v6 Full Plugin ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/releases/download/v6.0.1/Astra-Skills-v6.0.1-Plugin.zip)** for all 31 active entries. For individual skills or custom packs, [download the v6 source](https://github.com/TahashiburRahman/astra-6-3-skills/archive/refs/tags/v6.0.1.zip). A source ZIP is not a plugin ZIP. [Older release downloads](https://github.com/TahashiburRahman/astra-6-3-skills/releases/tag/v5.6.1) do not include the restored guides.

## Run with a local model

Follow [Local Codex + Ollama](LOCAL-CODEX.md) for the terminal setup and exactly which ZIP, if any, to use. No ZIP upload is needed for the local runtime.

## One skill in Codex

1. [Pick a skill](../CATALOG.md).
2. Copy its whole folder from `skills/` into `.agents/skills/` in your own project. Keep scripts, references, and assets alongside it.
3. Reopen the project in Codex and invoke the exact name, such as `$godot-map-graybox`.

The helpers that actually run code require a compatible local runtime. See individual skills for dependencies. PDF handling optionally uses pypdf 7.3.1 or newer stable 7.x; the Chromium probe optionally uses local Playwright and Chromium. Working on a Godot project requires Godot separately.

## Build plugin ZIPs

From the v6 source checkout, build all packs:

```sh
python tools/build_packs.py --out ./local-build
```

Or append one pack ID: `astra-skills-lab` (all 31 active entries), `astra-core` (Excel, Word, PowerPoint, and browser checks), `astra-office-and-data`, `astra-software-development`, `astra-game-development`, `astra-digital-marketing`, `astra-content-creation`, or `astra-local-utilities`.

To install the all-active **source checkout** through the Codex CLI marketplace:

```sh
codex plugin marketplace add .
codex plugin add astra-skills-lab@astra-lab-local
codex plugin list
```

Start a new session after installation. Attaching a ZIP to a ChatGPT conversation does not install it. This repo update does not upgrade the separately installed ChatGPT plugin.
