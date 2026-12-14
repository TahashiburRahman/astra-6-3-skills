"""Build the self-contained starter picker from the published catalog."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ENTRY = re.compile(r"(?m)^- \[([a-z0-9-]+)\]\(skills/\1/SKILL\.md\) — (.+)$")
START = {'xlsx-surgical-cell-patch': ('Edit an Excel cell', ['excel', 'xlsx', 'workbook', 'update', 'cells'], 'In [file], change [sheet and cell] from [exact old value] to [new value]. Keep the original and write a separate copy.'), 'docx-section-transplant': ('Move a Word section', ['word', 'docx', 'section'], 'Copy [section] from [source] to [destination] before [anchor]. Preserve both originals.'), 'offline-qr-asset-forge': ('Make a QR code', ['barcode', 'bangla', 'bengali', 'বাংলা', 'বাংলায়', 'কিউআর', 'কোড'], 'Make a PNG and SVG QR code for [exact text or URL]. Do not open the URL.'), 'design-regression-contract': ('Check layout and keyboard focus', ['mobile', 'website', 'layout', 'phone', 'keyboard', 'button', 'মোবাইলে', 'বাটন'], 'Use the local browser probe on [local page]. Record keyboard focus and clipped targets at [widths].'), 'local-link-preflight': ('Check local document links', ['markdown', 'broken', 'links', 'documentation'], 'Find broken relative links in [folder]. Do not open remote links.'), 'system-flow-explainer': ('Make an offline process diagram', ['diagram', 'explainer', 'flow'], 'Adapt the bundled offline example to explain [process]. Demonstrate each state.'), 'caption-timing-preflight': ('Check subtitle timing', ['srt', 'captions', 'subtitle', 'timing'], 'Check [subtitle file] and report overlaps and invalid cue boundaries.'), 'reversible-file-plan': ('Review file moves before applying them', ['files', 'rename', 'move', 'dry run'], 'Prepare a reversible plan for [moves]. Do not make the moves.'), 'rollup-measure-receipt': ('Reconcile report totals', ['rollup', 'report', 'ratio', 'balance', 'distinct'], 'Recompute [parent report] from [evidence]. Show what cannot be determined.'), 'data-shape-preflight': ('Check a CSV before import', ['csv', 'tsv', 'spreadsheet', 'import', 'columns'], 'Check [file] for ambiguous headers and row widths. Report only counts and positions.'), 'pptx-literal-text-patch': ('Edit one PowerPoint text run', ['pptx', 'powerpoint', 'slides', 'presentation'], 'Inspect [deck] and edit [slide and shape ID] from [exact old text] to [new text]. Save a fresh copy.'), 'pdf-local-page-toolkit': ('Merge, split, rotate or extract PDF pages', ['pdf', 'pages', 'merge', 'rotate', 'extract'], 'Use the local PDF toolkit on [files] for [operation and pages]. Keep the originals unchanged.'), 'office-pdf-share-preflight': ('Check what a document may reveal before sharing', ['leak', 'hidden', 'metadata', 'redaction', 'sharing', 'comments'], 'Scan [local copy] for supported hidden sharing signals. Report counts and blind spots, not sensitive values.'), 'offline-ci-log-triage': ('Triage a saved CI log', ['ci', 'npm', 'build', 'error', 'compiler', 'log'], 'Read [local saved log] without echoing it. Locate the candidate root diagnostic, or return unknown.')}


START.update({
    "godot-map-graybox": (
        "Block out a playable Godot level",
        ["godot", "graybox", "blockout", "level", "game", "map", "collision"],
        "Plan a playable route in [Godot project]. Record camera clearance, collision and a traversal checklist.",
    ),
    "campaign-evidence-brief": (
        "Plan a digital marketing campaign",
        ["marketing", "campaign", "ad", "conversion", "offer"],
        "Use [offer and audience notes] to define one outcome, comparison baseline and test window. Do not launch ads.",
    ),
    "creator-repurpose-kit": (
        "Repurpose an approved video or article",
        ["repurpose", "content", "video", "post", "social", "script"],
        "Turn [approved source] into [formats]. Keep claims, disclaimers and credits intact; do not publish.",
    ),
    "local-kpi-report-builder": (
        "Build a static KPI report",
        ["kpi", "metrics", "report", "marketing export"],
        "Build a static KPI snapshot from [export]. Show the formula, source subtotal and missing inputs.",
    ),
})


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
        if scripts.is_dir() or (root/"skills"/skill/"assets").is_dir():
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
