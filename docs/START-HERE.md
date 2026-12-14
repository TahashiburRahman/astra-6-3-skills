# Find your first Astra skill

Start with plain GPT-6.3 Astra. If it already gives you the right result and checks, skip the skill. Start with a bundled local tool when you need a repeatable artifact; use prompt-only guidance when it adds a specific constraint or verification step. Copy its prompt, open **your own project** in Codex, paste, and replace anything in brackets. If you already installed the skill, you can invoke it by its name (for example, `$minimum-diff-proof`) instead. A pasted link is a request to read the skill, not an installation. If Codex cannot open the link, [install the whole skill folder](INSTALL.md#one-skill-in-codex) or paste its instructions.

## Work with files

**Need to keep the rest of an Excel workbook intact?** See our [one-cell comparison and replay](../benchmarks/office/XLSX-PRESERVATION.md). Use the typed patch for an existing literal cell with a known old value, not for formulas or broad workbook redesign.

| I want to… | Choose |
| --- | --- |
| Make an offline SVG or PNG QR code, including Bengali text | [QR Asset Forge](../skills/offline-qr-asset-forge/SKILL.md) |
| Fix a few cells without rewriting the whole workbook | [XLSX Surgical Cell Patch](../skills/xlsx-surgical-cell-patch/SKILL.md) |
| Move a section between Word files without losing its images or lists | [DOCX Section Transplant](../skills/docx-section-transplant/SKILL.md) |

For these three skills, [install the whole skill folder](INSTALL.md#one-skill-in-codex) first so Codex has the bundled scripts. Then invoke the installed skill by name and provide only the relevant local files. Copying the `SKILL.md` link alone does not install anything.

## Fix a bug

**Optional: [Minimum Diff Proof](../skills/minimum-diff-proof/SKILL.md).** Use it when you want a small patch and evidence that a neighboring behavior still works.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/c56c3b6ed2e57a55a4f878e9652e2d032f2940af/skills/minimum-diff-proof/SKILL.md. My bug: [what I did, what happened, and what I expected]. Make the smallest safe fix and show me the test result.
```

### Try it without a project

In an empty scratch folder, create `price.py` with the following code, then open that folder in Codex and use the prompt above:

```python
def total_price(unit_price, quantity):
    return unit_price + quantity
```

For the bug description, say that three items priced at 4 each should cost 12, but the function returns 7. Ask for a second check with quantity zero, which should return 0. This is a first-run smoke test, not a model benchmark.

## Improve a webpage

**Use [Design Regression Contract](../skills/design-regression-contract/SKILL.md) when you need repeatable browser checks.** Its optional local probe requires the whole skill folder, Python Playwright 1.48+, and Chromium. It records keyboard focus, clipped targets, and viewport evidence. The prompt below is the manual alternative.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/c56c3b6ed2e57a55a4f878e9652e2d032f2940af/skills/design-regression-contract/SKILL.md. Improve this page at [file or route] for mobile. Keep the existing copy and behavior. Check the main button, keyboard focus, and layout at desktop and phone widths. Show what you could verify.
```

## Plan a feature

**Optional: [Product Spec Brief](../skills/product-spec-brief/SKILL.md).** Turn a rough idea into a small first version with examples of what done looks like.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/c56c3b6ed2e57a55a4f878e9652e2d032f2940af/skills/product-spec-brief/SKILL.md. My idea: [what I want to build and who it helps]. Write a short plan for the smallest useful version, with one example of what should work. Don't write code yet.
```

## Build a Godot level

**Optional: [Godot Map Graybox](../skills/godot-map-graybox/SKILL.md).** Start with a playable layout using simple shapes, not a full game or a polished art pass.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/c56c3b6ed2e57a55a4f878e9652e2d032f2940af/skills/godot-map-graybox/SKILL.md. In my Godot 4 project, build one small level for [kind of game] with a clear goal and restart. Give me the controls, run steps, and what you tested.
```

## Open a draft in Codex desktop

1. [Download the skill picker](https://github.com/TahashiburRahman/astra-6-3-skills/raw/refs/heads/main/docs/skill-picker.html?download=1), then open the saved HTML file in your browser. If that link opens as source or fails, [open the file on GitHub](skill-picker.html) and choose **Download raw file**. Keep the `.html` extension.
2. Search by task (try **debug**, **mobile**, **Excel**, or **Godot**), select a skill, and click **Open in Codex desktop**. This uses the [documented desktop link](https://learn.chatgpt.com/docs/app/commands#deep-links) to fill a new draft. It does not send the prompt, install a skill, select a model, or switch to your project for you. Add your task details and choose your project and model before sending.
3. If you use the web or the desktop link doesn't open, click **Copy prompt** and paste it into your own Codex session. If clipboard access is blocked, the picker selects the prompt so you can copy it manually.

The picker runs locally with no API key or network calls. Starter prompts link to a fixed snapshot of the published skill files. Codex needs access to read them unless you install the skill locally.

[Browse the full catalog](../CATALOG.md) · [Setup and packs](INSTALL.md) · [Docs home](README.md)
