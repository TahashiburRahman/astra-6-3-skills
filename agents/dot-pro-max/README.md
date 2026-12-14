# Astra Dot Pro Max 0.1.0

**Quick for simple tasks. Verify for important changes. Council only when you ask.**

This is a free, skills-only companion for people who want a repeatable project workflow. It is not the OpenAI Dot service, a new AI model, or a paid plan. It does not require a separate API key or server. Your AI host's usage limits still apply.

For a no-paid-API-key PC setup, see [Local Codex + Ollama](../../docs/LOCAL-CODEX.md).

## Choose a setup

### 1. Phone or ChatGPT Free: no installation

1. Open [START-HERE.txt](skills/dot-pro-max/references/START-HERE.txt).
2. Copy the whole file, then paste it into a new ChatGPT chat.
3. Send your task, for example: **“Verify my release checklist. Show which required tests passed, failed, or weren't run. Don't publish.”**
4. To continue later, copy the handoff into your own private notes. The [project-note template](skills/dot-pro-max/references/PROJECTS.example.txt) shows what to keep. Don't paste credentials or someone else's records.

No ZIP or API key is needed. In an ordinary chat, helper roles are different perspectives from one assistant, not separately running agents.

### 2. ChatGPT on the web: optional plugin ZIP

1. Download [Astra-Dot-Pro-Max-v0.1.0-Plugin.zip](Astra-Dot-Pro-Max-v0.1.0-Plugin.zip), not the full repository ZIP, Lite ZIP, or Astra Skills v6 ZIP.
2. On ChatGPT web, open **Plugins → Add ZIP file** if your account offers it. Upload that exact, still-zipped file.
3. Select **Astra Dot Pro Max** from the plugin picker and give it a task. If import is unavailable, use the no-install method above. See [plugin setup and availability](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

The plugin supplies the workflow only; it does not install the repository's Codex subagent profiles or enable missing tools.

### 3. Codex: use the repository profiles

1. Clone or download [this repo](https://github.com/TahashiburRahman/astra-6-3-skills) and open its root as a trusted project in Codex. No ZIP plugin import is needed here.
2. Ask: **“Use the `astra_dot_pro_max` profile in Verify mode to check my changelog and test evidence.”**
3. Keep the project open for follow-ups. The lead may reuse [Lite helpers and their responsibilities](../dot-lite/README.md#who-does-what). Council workers have one assigned viewpoint each. If your host cannot run workers, the lead should say so. [Codex plan limits](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) still apply.

## Try the three modes

| Mode | Example prompt | Helper budget |
| --- | --- | --- |
| Quick | “Explain what a release tag is in two sentences.” | None. |
| Verify | “Check whether the README setup matches what actually ships.” | Up to two, only for independent work. |
| Council | “Run Council: compare different fixes for a slow page. Do not deploy.” | Lead and up to five independent alternatives, if available. |

For a release, ask for three columns: **Passed / Failed / Not run**. Ask for an explicit **ready / not ready** verdict based on required checks. Publishing needs separate approval of the scope.

## Run the local routing checks

Use Python 3 from the repository root:

```sh
python3 agents/dot-pro-max/skills/dot-pro-max/scripts/route.py release --parallel-slots 2
python3 agents/dot-pro-max/skills/dot-pro-max/scripts/test_route.py
```

The router previews which helpers it would suggest. It does not launch them or grant permissions. The suite checks 12 routing scenarios and rejects negative worker capacity. These checks do not establish better answer quality, faster model responses, or lower token use than Lite. A live plugin import and an independent model comparison are separate tests.
