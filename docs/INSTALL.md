# Set up Astra Skills Lab v6.4.1

**Developed by Tahashibur Rahman.**

## ChatGPT Web: import the ZIP

1. [Download Astra Skills Lab v6.4.1](https://github.com/TahashiburRahman/astra-6-3-skills/releases/download/v6.4.1/Astra-Skills-Lab-v6.4.1.zip).
2. Open the [Plugins directory](https://chatgpt.com/plugins) on the web and select **Add ZIP file** if shown.
3. Choose the ZIP without extracting it. Check the imported plugin’s version and the original developer credit in its description. ChatGPT may show your account’s name in About → Developer for the imported copy.

Astra is free and bundles no paid API or connector. The [ZIP upload option](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) depends on your account and workspace settings. An imported copy does not automatically receive future updates. If you already installed an older copy, check its version before switching.

## Use in ChatGPT Free without installing

Copy this into a new ChatGPT chat. No task needed yet.

```text
Use Astra Skills Lab v6.4.1 in this chat. Read CATALOG.md from:
https://github.com/TahashiburRahman/astra-6-3-skills
Then wait for my task.
```

This uses Astra’s instructions in the current chat if ChatGPT can open the catalog. It does not install the plugin.

[Codex is also included on ChatGPT Free](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan), subject to usage limits and plugin availability.

## Run with a local model

Follow [Local Codex + Ollama](LOCAL-CODEX.md) for terminal setup. No archive upload is needed.

## One skill in Codex

1. [Pick a skill](../CATALOG.md).
2. Copy its whole folder from `skills/` into `.agents/skills/` in your own project. Keep scripts, references, and assets alongside it.
3. Reopen the project in Codex and invoke the exact name, such as `$godot-map-graybox`.

The helpers that actually run code require a compatible local runtime. See individual skills for dependencies. PDF handling optionally uses pypdf 7.3.1 or newer stable 7.x; the Chromium probe optionally uses local Playwright and Chromium. Working on a Godot project requires Godot separately.

## Install the source checkout in Codex

Clone the repository and run these commands in its root. This route uses the source checkout, not the web ZIP upload:

```sh
git clone https://github.com/TahashiburRahman/astra-6-3-skills.git
cd astra-6-3-skills
codex plugin marketplace add .
codex plugin add astra-skills-lab@astra-lab-local
codex plugin list
```

Start a new session after installation. Attaching a ZIP to a ChatGPT conversation does not install it. This does not upgrade an independently imported copy on someone else’s ChatGPT account.
