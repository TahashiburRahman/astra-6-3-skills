"""Build the self-contained starter picker from the published catalog."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ENTRY = re.compile(r"(?m)^- \[([a-z0-9-]+)\]\(skills/\1/SKILL\.md\) — (.+)$")
START = {
    "minimum-diff-proof": ("Fix a bug", ["debug", "troubleshoot", "broken", "বাগ"], "My bug: [what I did, what happened, and what I expected]. Make the smallest safe fix and show me the test result."),
    "design-regression-contract": ("Improve a webpage", ["mobile", "phone", "button", "layout", "website", "fix", "css", "frontend", "ui", "responsive", "ওয়েবসাইট", "মোবাইলে", "বাটন"], "Improve [page or file] on mobile without breaking the existing flow. Check the main button, focus, and desktop/phone layouts."),
    "product-spec-brief": ("Plan a feature", ["idea", "app", "requirements"], "My idea: [what to build and who it helps]. Write a short plan for the smallest useful version. Don't write code yet."),
    "godot-map-graybox": ("Build a Godot level", ["game", "map", "scene", "playable", "make"], "In my Godot 4 project, build one small level for [kind of game] with a clear goal and restart. Give me the controls and test steps."),
    "offline-qr-asset-forge": ("Make a QR code", ["barcode", "bengali", "বাংলা", "print"], "Make an SVG and PNG QR code for [the exact text or URL]. Don't open the encoded link. Tell me what you verified."),
    "xlsx-surgical-cell-patch": ("Correct a few Excel cells", ["xlsx", "workbook", "spreadsheet", "update", "excel"], "In [workbook], correct [sheet, cell, old value, new value]. Keep the original and write a separate copy."),
    "docx-section-transplant": ("Move a Word document section", ["docx", "office"], "Copy [section between these headings] from [source.docx] into [destination.docx] before [anchor]. Preserve lists, images, and links, and keep both originals."),
}


def render(root=ROOT):
    purposes = dict(ENTRY.findall((root/"CATALOG.md").read_text(encoding="utf-8")))
    categories = {skill: cat["name"] for cat in json.loads(
        (root/"categories.json").read_text(encoding="utf-8")
    ) for skill in cat["skills"]}
    skills = {p.parent.name for p in (root/"skills").glob("*/SKILL.md")}
    if not (set(purposes) == set(categories) == skills and set(START) <= skills):
        raise ValueError("The starter picker requires matching catalog, categories and skill folders.")
    rows = []
    for skill in [*START, *sorted(skills - set(START))]:
        row = dict(id=skill, category=categories[skill], purpose=purposes[skill])
        scripts = root/"skills"/skill/"scripts"
        if skill not in {"design-regression-contract", "skill-improvement-loop"} and any(
            p.is_file() and not p.name.startswith(("test_", ".")) for p in scripts.glob("*")
        ):
            row["localSetup"] = True
        if skill in START:
            row.update(zip(("task", "aliases", "example"), START[skill]))
        rows.append(row)
    block = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    template = (root/"docs/starter-picker.template.html").read_text(encoding="utf-8")
    assert template.count("__ASTRA_INVENTORY__") == 1
    return template.replace("__ASTRA_INVENTORY__", block)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the checked-in picker is current")
    args = parser.parse_args()
    out = ROOT/"docs/skill-picker.html"
    html = render()
    if args.check:
        if not out.is_file() or out.read_text(encoding="utf-8") != html:
            parser.error("starter picker is stale; run python tools/build_starter_picker.py")
    else:
        out.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
