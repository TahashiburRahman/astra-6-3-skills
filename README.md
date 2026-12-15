# Astra Skills 6.0.1

**Developed by Tahashibur Rahman.**

Ready-to-install plugin ZIPs are no longer distributed here. Use the source checkout with Codex or the starter prompts below.

![Astra Skills 6.0.1: active tools and guides](docs/assets/astra-63-banner.svg)

Pick a task. Astra gives your coding agent a focused workflow, with local helpers where available. No separate API key is required by the workflows.

| I want to… | Start here |
| --- | --- |
| Find the first real error in a failed build | [Software development](docs/START-HERE.md#software-development) |
| Block out a playable Godot level | [Game development](docs/START-HERE.md#game-development) |
| Plan a campaign or make sense of campaign results | [Digital marketing](docs/START-HERE.md#digital-marketing) |
| Turn one approved video into several formats | [Content creation](docs/START-HERE.md#content-creation) |
| Change one Excel cell without rewriting the workbook | [Microsoft Office](docs/START-HERE.md#microsoft-office) |

[ChatGPT Web setup](#chatgpt-web-setup) · [Codex install](docs/INSTALL.md#install-the-source-checkout-in-codex) · [Attribution](docs/ATTRIBUTION.md) · [31 active workflows](CATALOG.md) · [Historical skills](docs/ARCHIVE.md) · [What was tested](docs/TESTING.md)

v6 keeps the 14 existing tools and workflows active and restores 17 guides. Restored guides are not claimed as benchmark wins. The older collection is indexed separately so it doesn't load by default.

## ChatGPT Web setup

Open a new ChatGPT chat and paste this prompt. No task or ZIP is needed for this step.

```text
Set up this chat to use Astra Skills Lab v6.0.1, developed by Tahashibur Rahman.
Open the official catalog:
https://github.com/TahashiburRahman/astra-6-3-skills/blob/v6.0.1/CATALOG.md

If you can read the catalog, confirm that it is available in this chat and wait for my next message. Do not start a task or choose a skill yet. If you cannot open the catalog, ask me to paste it instead.
```

This sets up the current conversation only. It does not download files, install a plugin, or change the Developer field in Plugin Settings.

## Run on your PC without a paid API key

[Local Codex + Ollama setup](docs/LOCAL-CODEX.md). Local Codex uses a source checkout, not a plugin ZIP upload.

## Astra Dot Lite

Continue a project from your own notes, with optional helper agents for planning, research, coding, QA, reviews, and documentation.

- **ChatGPT Free / phone:** Copy [the starter prompt](agents/dot-lite/skills/dot-lite/references/START-HERE.txt) into a new chat. No ZIP needed.
- **Codex:** Open a trusted checkout for the repo’s subagent profiles. See [setup and all helper roles](agents/dot-lite/README.md).

## Astra Dot Pro Max

A separate add-on that handles quick tasks directly and uses a limited number of helpers for verification and requested Council reviews.

- [New developer setup and examples](agents/dot-pro-max/README.md)
- [Phone / ChatGPT Free starter prompt](agents/dot-pro-max/skills/dot-pro-max/references/START-HERE.txt) (copy and paste, no ZIP)
