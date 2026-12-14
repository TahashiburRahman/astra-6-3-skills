"""Compare a one-cell Astra patch with an openpyxl read/edit/save on a synthetic workbook."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import openpyxl
from openpyxl.styles import Font

ROOT = Path(__file__).resolve().parents[2]
PATCHER = ROOT / "skills/xlsx-surgical-cell-patch/scripts/patch.py"
AUDIT = "customXml/item1.xml"
TARGET = "xl/worksheets/sheet1.xml"
CONTENT = "http://schemas.openxmlformats.org/package/2006/content-types"
RELS = "http://schemas.openxmlformats.org/package/2006/relationships"


def parts(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        return {name: z.read(name) for name in z.namelist()}


def fixture(folder):
    base, result = folder / "base.xlsx", folder / "source.xlsx"
    book = openpyxl.Workbook()
    main = book.active
    main.title = "Orders"
    main["B2"] = 17
    main["B2"].font = Font(bold=True)
    main["C2"] = "=B2*2"
    book.create_sheet("Notes")["A1"] = "Keep this sheet"
    book.save(base)

    files = parts(base)
    types = ET.fromstring(files["[Content_Types].xml"])
    ET.SubElement(types, f"{{{CONTENT}}}Override", PartName="/" + AUDIT, ContentType="application/xml")
    rels = ET.fromstring(files["xl/_rels/workbook.xml.rels"])
    ET.SubElement(rels, f"{{{RELS}}}Relationship", Id="rIdAudit",
                  Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/customXml",
                  Target="../" + AUDIT)
    files["[Content_Types].xml"] = ET.tostring(types)
    files["xl/_rels/workbook.xml.rels"] = ET.tostring(rels)
    files[AUDIT] = b'<audit xmlns="urn:astra:synthetic-audit">keep-172</audit>'
    with ZipFile(result, "w", ZIP_DEFLATED) as z:
        for name, payload in files.items():
            z.writestr(name, payload)
    return result


def inspect(source_parts, output):
    actual = parts(output)
    book = openpyxl.load_workbook(output)
    untouched = set(source_parts) - {TARGET}
    return {
        "value_correct": book["Orders"]["B2"].value == 23,
        "target_style_kept": book["Orders"]["B2"].font.bold is True,
        "formula_text_kept": book["Orders"]["C2"].value == "=B2*2",
        "audit_payload_kept": actual.get(AUDIT) == source_parts[AUDIT],
        "unrelated_parts_byte_identical": sum(actual.get(k) == source_parts[k] for k in untouched),
        "unrelated_parts_total": len(untouched),
        "changed_or_missing": sorted(k for k in source_parts if actual.get(k) != source_parts[k]),
    }


def main():
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        source = fixture(folder)
        before = hashlib.sha256(source.read_bytes()).hexdigest()
        original = parts(source)
        astra, baseline, refused = (folder / name for name in ("astra.xlsx", "baseline.xlsx", "refused.xlsx"))
        request = folder / "edit.json"
        edit = {"sheet": "Orders", "cell": "B2",
                "expected": {"type": "number", "value": 17},
                "replace": {"type": "number", "value": 23}}
        request.write_text(json.dumps({"edits": [edit]}), encoding="utf-8")
        subprocess.run([sys.executable, str(PATCHER), str(source), str(request), str(astra)],
                       check=True, capture_output=True)
        book = openpyxl.load_workbook(source)
        cell = book["Orders"]["B2"]
        assert type(cell.value) is int and cell.value == 17
        cell.value = 23
        book.save(baseline)

        edit["expected"]["value"] = 18
        request.write_text(json.dumps({"edits": [edit]}), encoding="utf-8")
        stale = subprocess.run([sys.executable, str(PATCHER), str(source), str(request), str(refused)],
                               capture_output=True)
        results = {"openpyxl_version": openpyxl.__version__,
                   "astra": inspect(original, astra),
                   "openpyxl_round_trip": inspect(original, baseline),
                   "astra_refused_stale_value_without_output": stale.returncode != 0 and not refused.exists(),
                   "source_unchanged": hashlib.sha256(source.read_bytes()).hexdigest() == before}
        print(json.dumps(results, indent=2))
        checked = results["astra"]
        assert all(checked[k] for k in ("value_correct", "target_style_kept", "formula_text_kept", "audit_payload_kept"))
        assert checked["changed_or_missing"] == [TARGET]
        assert results["openpyxl_round_trip"]["value_correct"]
        assert results["astra_refused_stale_value_without_output"] and results["source_unchanged"]


if __name__ == "__main__":
    main()
