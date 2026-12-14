# Astra Dot Lite

A lightweight, skills-only companion for Astra. No server or separate API key is required by this package. It does not copy OpenAI Dot’s data, tools, or background jobs.

For a no-paid-API-key PC setup, see [Local Codex + Ollama](../../docs/LOCAL-CODEX.md).

## ChatGPT Free on a phone

1. Open [START-HERE.txt](skills/dot-lite/references/START-HERE.txt), copy it, and paste it into a new ChatGPT chat.
2. Describe the task or attach/paste your own project notes. Use [PROJECTS.example.txt](skills/dot-lite/references/PROJECTS.example.txt) to start one. Save updated notes privately and bring them into the next chat.
3. No ZIP upload is needed on this route. Helper roles are perspectives, not separate workers; normal Free usage limits apply.

## Optional skills-only plugin

Download [Astra-Dot-Lite-Plugin.zip](Astra-Dot-Lite-Plugin.zip). In ChatGPT **on the web**, open **Plugins → Add ZIP file** if your account shows that option, then select this exact ZIP. Do not select GitHub’s **Download ZIP** or the **Astra Skills v6 Full Plugin ZIP** for this add-on. Invoke **Astra Dot Lite** from the plugin picker and give it a task. If import is unavailable, use the phone instructions above. See [OpenAI’s plugin guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

## Codex subagents

Open a trusted checkout of this repository in Codex and ask: “Use the Dot Lite Lead and delegate only independent work to the relevant Dot Lite helpers.” The repo profiles are under [`.codex/agents`](../../.codex/agents); the plugin ZIP does not install them. Only claim worker runs if the host actually supports and reports them. [Codex Free](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) is usage-limited.

## Who does what

| Profile | Job |
| --- | --- |
| Lead | Owns the task, picks only useful helpers, validates findings, and gives the final answer. |
| Planner | Prioritizes tasks, dependencies, and the next reversible step. |
| Researcher | Verifies current facts and links primary sources; labels inferences. |
| Builder | Implements the smallest complete authorized change and records what changed. |
| QA Tester | Runs core and boundary checks, distinguishes test environments, and reports skips. |
| Defensive Reviewer | Checks privacy, permissions, and reliability; proposes defensive fixes only. |
| Docs Writer | Explains setup, usage, or release changes in language the intended audience can use. |
| Independent Reviewer | Checks candidate answers against the brief and recommends the best-supported one, or calls a tie. |
| Handoff Editor | Updates a portable, redacted project note with only the facts needed later. |
