# Start with one task

**ChatGPT Web:** Paste the [repo link](https://github.com/TahashiburRahman/astra-6-3-skills) into a new chat for guidance, or [import the plugin ZIP](INSTALL.md#chatgpt-web-import-the-zip) if your account supports it.

**Codex:** Install [one skill or a pack](INSTALL.md#one-skill-in-codex), then adapt an example below to your own files or goals. The files need to be in the agent's workspace. For file edits, start with a copy.

## Software development

- [Debug a failed build](../skills/offline-ci-log-triage/SKILL.md): “Use `$offline-ci-log-triage` on `build.log`. Point to the first likely cause without exposing raw log lines.”
- [Check a mobile UI change](../skills/design-regression-contract/SKILL.md): “Use `$design-regression-contract` to check the keyboard path and narrow layout. Tell me what you actually ran.”

## Game development

- [Block out a Godot level](../skills/godot-map-graybox/SKILL.md): “Use `$godot-map-graybox` to plan a playable route from the village entrance to the tower. Start with collision, camera clearance and two landmarks.”
- [Bring in 3D models](../skills/godot-model-pipeline/SKILL.md) or [decide which scene owns state](../skills/godot-scene-architecture/SKILL.md). The guides do not install Godot or run your project by themselves.

## Digital marketing

- [Plan a campaign](../skills/campaign-evidence-brief/SKILL.md): “Use `$campaign-evidence-brief` to turn this offer into one testable campaign. Define the audience, one conversion, and a fair comparison.”
- [Make a KPI snapshot](../skills/local-kpi-report-builder/SKILL.md) from a supplied export. There is no ad-account connection or publishing.

## Content creation

- [Repurpose a video](../skills/creator-repurpose-kit/SKILL.md): “Use `$creator-repurpose-kit` to make a short video outline and a standalone post from this approved script. Keep the claims and credits intact.”
- [Check subtitle timing](../skills/caption-timing-preflight/SKILL.md) or [review an SVG export](../skills/vector-export-audit/SKILL.md).

## Microsoft Office

- [Correct one Excel cell](../skills/xlsx-surgical-cell-patch/SKILL.md): “Use `$xlsx-surgical-cell-patch`. Change `Orders!B2` from 17 to 23 in a new copy. Stop if the old value doesn't match.”
- [Move a Word section](../skills/docx-section-transplant/SKILL.md), [replace exact PowerPoint text](../skills/pptx-literal-text-patch/SKILL.md) or [check a copy before sharing](../skills/office-pdf-share-preflight/SKILL.md).

[All active workflows](../CATALOG.md) · [Historical skills](ARCHIVE.md) · [Testing](TESTING.md)

## Offline picker

[Open the picker on GitHub](skill-picker.html), choose **Download raw file**, and open the saved HTML. It can copy a prompt or prefill a Codex draft. It does not install a skill or send the draft.
