# Run Codex and Astra with a local model

**No plugin ZIP is needed for local Codex.** Install the Codex CLI and Ollama on your computer, then open the extracted source folder or a Git checkout. The example model runs on your hardware; it is not hosted Codex, GPT-6.3, or a substitute for Codex Cloud.

## Which file should I download?

| What you want to do | What to download or upload |
| --- | --- |
| Run Astra profiles in local Codex | Clone this repo or use [GitHub's source ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/archive/refs/heads/main.zip). Extract the ZIP and open the extracted repo root. Do not upload this ZIP to ChatGPT. |
| Import Dot Pro Max as a plugin | Upload [Astra-Dot-Pro-Max-v0.1.0-Plugin.zip](../agents/dot-pro-max/Astra-Dot-Pro-Max-v0.1.0-Plugin.zip) unchanged via ChatGPT web **Plugins → Add ZIP file**, if offered. |
| Import Dot Lite as a plugin | Use [Astra-Dot-Lite-Plugin.zip](../agents/dot-lite/Astra-Dot-Lite-Plugin.zip) the same way. |
| Import the full Astra Skills v6 pack | Use [Astra-Skills-v6.0.1-Plugin.zip](https://github.com/TahashiburRahman/astra-6-3-skills/releases/download/v6.0.1/Astra-Skills-v6.0.1-Plugin.zip), not a source ZIP or a Dot add-on. |
| Use Pro Max from a phone without installing anything | Copy the [starter prompt](../agents/dot-pro-max/skills/dot-pro-max/references/START-HERE.txt) into a normal ChatGPT chat. No ZIP. |

## Local setup

1. Install the [Codex CLI](https://learn.chatgpt.com/docs/codex/cli) and [Ollama](https://docs.ollama.com/quickstart) using the instructions for your OS. Open Ollama and keep it running. On Linux, if Ollama is not already running as a service, start `ollama serve` in a separate terminal.
2. Download the local model once. [Ollama lists gpt-oss:20b at about 14 GB](https://ollama.com/library/gpt-oss:20b); leave extra free space and memory for context and coding tools. Avoid a `-cloud` model if you want local inference.

   ```sh
   ollama pull gpt-oss:20b
   ollama list
   ```

3. Clone the repo and open its folder, or open the root of the extracted source ZIP:

   ```sh
   git clone https://github.com/TahashiburRahman/astra-6-3-skills.git
   cd astra-6-3-skills
   ```

4. Start with a read-only session:

   ```sh
   codex --oss --local-provider ollama -m gpt-oss:20b -s read-only -c 'web_search="disabled"'
   ```

   The local model requires no paid OpenAI API key. This command disables Codex web search; don't enable other networked tools if you want a local-only workflow. See the [Ollama Codex integration](https://github.com/ollama/ollama/blob/main/docs/integrations/codex.mdx).

5. Check the model shown in the session with `/status`. Try: **“Follow agents/dot-pro-max/skills/dot-pro-max/SKILL.md in Quick mode. Read README.md and tell me which ZIP I should upload for Pro Max. Cite the file and make no changes.”** Expect the exact Pro Max filename from the table above and no changes. When you are ready for edits, use workspace-write on a trusted test project and review the diff. Do not start with Council on limited hardware.

## If setup stalls

- **Connection refused:** Start Ollama, then verify it responds with `ollama list`.
- **Model not listed:** Complete the pull and verify you selected the local, non-cloud model.
- **Out of memory or very slow:** Start with a short task and a smaller, tool-capable local model if needed. Its answers and tool handling may differ; don't count its results as a gpt-oss:20b benchmark.
- **Only want OpenAI-hosted inference:** Sign in using regular Codex and follow [your plan's allowance](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan). This is distinct from running an Ollama model.

## Compare results without guessing

Use the same repository state and task for the local model, hosted Codex, and Dot. Try a read-only README lookup and a small bug fix in separate resettable checkouts. Record the exact model, elapsed time, files changed, and test results; mark unavailable tools or runs as **not run**. Do not present local inference as equivalent to an OpenAI-hosted model or to Dot's connected tools.
