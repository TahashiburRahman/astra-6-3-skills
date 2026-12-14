"""Read-only artifact checks for the six trusted public-fixture Astra Office A/B outputs."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import docx
from lxml import etree
import openpyxl
from pptx import Presentation

INPUT_HASHES = {
    "excel": "c3f17156ab7c192571ecfc742e88c16a4b7243a4d4b4a420fcb68dec44e10196",
    "word": "eca7384a68eb499231a1079898dae51e3e17930cf4d6f4316478d0dc91c0ce8d",
    "slides": "9bc9d6c5830d93e4e8c8e6ac8bf58c919692616432c53e5bb108415d6184ac46",
}
SCOPE = {
    "excel": ("xlsx", {"xl/worksheets/sheet1.xml"}),
    "word": ("docx", {"word/document.xml", "word/numbering.xml"}),
    "slides": ("pptx", {"ppt/slides/slide1.xml"}),
}
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def members(path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 16 * 1024 * 1024:
        raise ValueError("expected a regular local fixture under the file limit")
    with ZipFile(path) as archive:
        entries = archive.infolist()
        if (
            len(entries) > 512
            or sum(e.file_size for e in entries) > 32 * 1024 * 1024
            or len({e.filename.casefold() for e in entries}) != len(entries)
            or any(e.flag_bits & 1 for e in entries)
            or archive.testzip() is not None
        ):
            raise ValueError("unsupported or damaged Office archive")
        return {e.filename: archive.read(e) for e in entries}


def expect_input(task, path):
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 16 * 1024 * 1024:
        raise ValueError("not a regular public fixture")
    if hashlib.sha256(path.read_bytes()).hexdigest() != INPUT_HASHES[task]:
        raise ValueError(f"{task} input does not match the published fixture")


def xpath(node, path):
    return etree.XPath(path, namespaces=NS)(node)


def bullet(document, paragraph):
    props = xpath(paragraph._p, "./w:pPr/w:numPr")[0]
    level = xpath(props, "./w:ilvl/@w:val")[0]
    list_id = xpath(props, "./w:numId/@w:val")[0]
    numbering = document.part.numbering_part.element
    abstract = xpath(numbering, f"./w:num[@w:numId='{int(list_id)}']/w:abstractNumId/@w:val")[0]
    row = xpath(numbering, f"./w:abstractNum[@w:abstractNumId='{int(abstract)}']/w:lvl[@w:ilvl='{int(level)}']")[0]
    return level, xpath(row, "./w:numFmt/@w:val"), xpath(row, "./w:lvlText/@w:val"), xpath(row, "./w:rPr/w:rFonts/@w:ascii")


def excel(source, output):
    a = openpyxl.load_workbook(source)["Sheet1"]
    b = openpyxl.load_workbook(output)["Sheet1"]

    def grid(sheet):
        return [(c.coordinate, c.value, c.style_id, c.data_type)
                for row in sheet for c in row if c.coordinate != "C3"]

    cell_ok = b["C3"].value == "Carretera B" and b["C3"].style_id == a["C3"].style_id
    return cell_ok, grid(a) == grid(b)


def word(source, output):
    a, b = docx.Document(source), docx.Document(output)
    old, new = [p.text for p in a.paragraphs], [p.text for p in b.paragraphs]
    at = next(i for i, text in enumerate(old) if text.startswith("Concentrated ownership"))
    copied = next(p for p in a.paragraphs if p.text.startswith("Anticompetitive practices"))
    inserted = b.paragraphs[at]
    correct = inserted.text == copied.text and bullet(a, copied) == bullet(b, inserted)
    return correct, new[:at] + new[at + 1:] == old


def slides(source, output):
    a, b = Presentation(source), Presentation(output)
    old = next(s.table for s in a.slides[0].shapes if s.has_table)
    new = next(s.table for s in b.slides[0].shapes if s.has_table)
    correct = old.cell(0, 2).text == "Minor" and new.cell(0, 2).text == "Secondary"
    neighbors = len(old.rows) == len(new.rows) and len(old.columns) == len(new.columns) and all(
        old.cell(i, j).text == new.cell(i, j).text
        for i in range(len(old.rows)) for j in range(len(old.columns)) if (i, j) != (0, 2)
    )
    return correct, neighbors


def grade(root):
    results = {}
    checkers = {"excel": excel, "word": word, "slides": slides}
    for task, (ext, intended_parts) in SCOPE.items():
        for arm in ("off", "on"):
            key = f"{task}_{arm}"
            folder = root / key
            source = folder / (f"destination.{ext}" if task == "word" else f"input.{ext}")
            output = folder / f"output.{ext}"
            expect_input(task, source)
            if task == "word":
                expect_input(task, folder / "source.docx")
            old, new = members(source), members(output)
            changed = {part for part in old.keys() | new.keys() if old.get(part) != new.get(part)}
            try:
                correct, neighbors = checkers[task](source, output)
            except (IndexError, KeyError, StopIteration, ValueError):
                correct = neighbors = False
            results[key] = {
                "intended_edit": correct,
                "neighbor_content": neighbors,
                "unchanged_parts": len(old.keys() - changed),
                "changed_parts": sorted(changed),
                "beyond_intended_parts": sorted(changed - intended_parts),
            }
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial_root", type=Path, help="directory containing the six isolated trial folders")
    args = parser.parse_args()
    try:
        results = grade(args.trial_root)
    except (OSError, ValueError) as err:
        parser.exit(2, f"Could not verify trial artifacts: {err}\n")
    print(json.dumps(results, indent=2))
    return int(not all(row["intended_edit"] and row["neighbor_content"] for row in results.values()))


if __name__ == "__main__":
    raise SystemExit(main())
