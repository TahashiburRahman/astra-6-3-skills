# Find your first Astra skill

Pick the task that sounds like yours. Copy its prompt, open **your own project** in Codex, paste, and replace anything in brackets. If you already installed the skill, you can invoke it by its name (for example, `$minimum-diff-proof`) instead. A pasted link is a request to read the skill, not an installation. If Codex cannot open the link, [install the whole skill folder](INSTALL.md#one-skill-in-codex) or paste its instructions.

## Fix a bug

**Use [Minimum Diff Proof](../skills/minimum-diff-proof/SKILL.md).** You'll get a small patch, a check for the bug, and a check that a nearby behavior still works.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/main/skills/minimum-diff-proof/SKILL.md. My bug: [what I did, what happened, and what I expected]. Make the smallest safe fix and show me the test result.
```

## Improve a webpage

**Use [Design Regression Contract](../skills/design-regression-contract/SKILL.md).** Tell Codex which page feels crowded, clips, or hides the main button. It checks the fix without changing the rest of the site.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/main/skills/design-regression-contract/SKILL.md. Improve this page at [file or route] for mobile. Keep the existing copy and behavior. Check the main button, keyboard focus, and layout at desktop and phone widths. Show what you could verify.
```

## Plan a feature

**Use [Product Spec Brief](../skills/product-spec-brief/SKILL.md).** Turn a rough idea into a small first version with examples of what done looks like.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/main/skills/product-spec-brief/SKILL.md. My idea: [what I want to build and who it helps]. Write a short plan for the smallest useful version, with one example of what should work. Don't write code yet.
```

## Build a Godot level

**Use [Godot Map Graybox](../skills/godot-map-graybox/SKILL.md).** Start with a playable layout using simple shapes, not a full game or a polished art pass.

```text
Read and follow https://raw.githubusercontent.com/TahashiburRahman/astra-6-3-skills/main/skills/godot-map-graybox/SKILL.md. In my Godot 4 project, build one small level for [kind of game] with a clear goal and restart. Give me the controls, run steps, and what you tested.
```

## Work with files

| I want to… | Choose |
| --- | --- |
| Make an offline SVG or PNG QR code, including Bengali text | [QR Asset Forge](../skills/offline-qr-asset-forge/SKILL.md) |
| Fix a few cells without rewriting the whole workbook | [XLSX Surgical Cell Patch](../skills/xlsx-surgical-cell-patch/SKILL.md) |
| Move a section between Word files without losing its images or lists | [DOCX Section Transplant](../skills/docx-section-transplant/SKILL.md) |

Use the picker below to make a prompt for any of these, or use the same pattern as the examples and include just the relevant local files.

## Open a draft in Codex desktop

1. [Download the skill picker](https://github.com/TahashiburRahman/astra-6-3-skills/raw/refs/heads/main/docs/skill-picker.html?download=1), then open the saved HTML file in your browser. If it opens as source, save it with an `.html` extension first.
2. Search by task (try **debug**, **mobile**, **Excel**, or **Godot**), select a skill, and click **Open in Codex desktop**. This uses the [documented desktop link](https://learn.chatgpt.com/docs/app/commands#deep-links) to fill a new draft. It does not send the prompt, install a skill, select a model, or switch to your project for you. Add your task details and choose your project and model before sending.
3. If you use the web or the desktop link doesn't open, click **Copy prompt** and paste it into your own Codex session. If clipboard access is blocked, the picker selects the prompt so you can copy it manually.

The picker runs locally with no API key or network calls. Skill links are public GitHub files; Codex needs access to read those links unless you install the skill locally.

[Browse the full catalog](../CATALOG.md) · [Setup and packs](INSTALL.md) · [Docs home](README.md)
