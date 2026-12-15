# Install Astra 6.0.1

**Developed by Tahashibur Rahman.**

Get the [official source repository](https://github.com/TahashiburRahman/astra-6-3-skills). Ready-to-install plugin ZIP downloads are withdrawn from the current distribution.

## ChatGPT Web setup

Open a new ChatGPT chat and paste this prompt. No task or ZIP is needed for this step.

```text
Set up this chat to use Astra Skills Lab v6.0.1, developed by Tahashibur Rahman.
Open the official catalog:
https://github.com/TahashiburRahman/astra-6-3-skills/blob/v6.0.1/CATALOG.md

If you can read the catalog, confirm that it is available in this chat and wait for my next message. Do not start a task or choose a skill yet. If you cannot open the catalog, ask me to paste it instead.
```

This sets up the current conversation only. It does not download files, install a plugin, or change the Developer field in Plugin Settings.

## Run with a local model

Follow [Local Codex + Ollama](LOCAL-CODEX.md) for terminal setup. No archive upload is needed.

## One skill in Codex

1. [Pick a skill](../CATALOG.md).
2. Copy its whole folder from `skills/` into `.agents/skills/` in your own project. Keep scripts, references, and assets alongside it.
3. Reopen the project in Codex and invoke the exact name, such as `$godot-map-graybox`.

The helpers that actually run code require a compatible local runtime. See individual skills for dependencies. PDF handling optionally uses pypdf 7.3.1 or newer stable 7.x; the Chromium probe optionally uses local Playwright and Chromium. Working on a Godot project requires Godot separately.

## Install the source checkout in Codex

To install the all-active **source checkout** through the Codex CLI marketplace:

```sh
codex plugin marketplace add .
codex plugin add astra-skills-lab@astra-lab-local
codex plugin list
```

Start a new session after installation. Attaching a ZIP to a ChatGPT conversation does not install it. This repo update does not upgrade the separately installed ChatGPT plugin.
