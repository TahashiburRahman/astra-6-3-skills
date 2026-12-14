#!/usr/bin/env python3
"""Inspect or patch one explicitly identified PowerPoint shape text run."""
import argparse
from collections import Counter
from copy import copy
from dataclasses import dataclass, field
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import stat
import sys
import tempfile
from xml.parsers import expat
from xml.sax.saxutils import escape
from zipfile import BadZipFile, ZipFile

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
SLIDE = re.compile(r"ppt/slides/slide[1-9][0-9]*\.xml\Z")
LIMIT = 128 * 1024 * 1024
XML_LIMIT = 8 * 1024 * 1024
TEXT_LIMIT = 4096


def require(condition, message):
    if not condition:
        raise ValueError(message)


@dataclass
class Element:
    tag: str
    attrs: dict
    start: int
    end: int = 0
    children: list = field(default_factory=list)
    value: list = field(default_factory=list)

    def named(self, ns, name):
        return [el for el in self.children if el.tag == f"{ns} {name}"]

    def one(self, ns, name):
        nodes = self.named(ns, name)
        require(len(nodes) == 1, f"expected one {name}; found {len(nodes)}")
        return nodes[0]


def parse(raw):
    require(len(raw) <= XML_LIMIT, "XML part is too large")
    raw.decode("utf-8-sig")
    parser = expat.ParserCreate(namespace_separator=" ")
    root = None
    stack = []
    count = 0

    def start(name, attrs):
        nonlocal root, count
        count += 1
        require(count <= 100000 and len(stack) < 80, "XML structure limit exceeded")
        current = Element(name, attrs, parser.CurrentByteIndex)
        if stack:
            stack[-1].children.append(current)
        else:
            root = current
        stack.append(current)

    def end(_):
        stack.pop().end = parser.CurrentByteIndex

    def chars(value):
        if stack:
            stack[-1].value.append(value)

    def declaration(_version, encoding, _standalone):
        require(encoding is None or encoding.lower() == "utf-8", "only UTF-8 XML is supported")

    def forbid(*_):
        raise ValueError("DTD and entities are not supported")

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.CharacterDataHandler = chars
    parser.XmlDeclHandler = declaration
    parser.StartDoctypeDeclHandler = forbid
    parser.EntityDeclHandler = forbid
    parser.ExternalEntityRefHandler = forbid
    parser.Parse(raw, True)
    return root


def members(z):
    items = z.infolist()
    require(0 < len(items) <= 4096, "ZIP member count outside supported limits")
    seen = set()
    for item in items:
        name = item.filename
        path = PurePosixPath(name)
        lower = name.casefold()
        require(item.orig_filename == name and not path.is_absolute() and
                "\\" not in name and ":" not in name and
                not any(p in ("", ".", "..") for p in name.rstrip("/").split("/")),
                "unsupported ZIP member path")
        require(lower not in seen, "duplicate ZIP member name")
        seen.add(lower)
        entry_kind = stat.S_IFMT(item.external_attr >> 16) if item.create_system == 3 else 0
        require(entry_kind in (0, stat.S_IFREG, stat.S_IFDIR), "special ZIP member is not supported")
        require((item.flag_bits & 1) == 0, "encrypted ZIP members are not supported")
        require(not any(part in ("_xmlsignatures", "_signatures") for part in lower.split("/")) and
                "vbaproject" not in lower and "vbadata" not in lower,
                "signed or macro-bearing presentations are not supported")
    require(sum(x.file_size for x in items) <= LIMIT, "presentation exceeds uncompressed size limit")
    types = parse(read_xml(z, "[Content_Types].xml"))
    require(types.tag == f"{CT} Types", "unsupported content types document")
    type_values = " ".join(el.attrs.get("ContentType", "").casefold() for el in types.children)
    require("macroenabled" not in type_values and "vbaproject" not in type_values and
            "digital-signature" not in type_values,
            "signed or macro-bearing presentations are not supported")
    expected = [el for el in types.named(CT, "Override")
                if el.attrs.get("PartName") == "/ppt/presentation.xml"]
    require(len(expected) == 1 and expected[0].attrs.get("ContentType") ==
            "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml",
            "expected a standard .pptx presentation")
    return items


def read_xml(z, path):
    require(z.getinfo(path).file_size <= XML_LIMIT, f"XML part is too large: {path}")
    return z.read(path)


def slide_part(z, number):
    presentation = parse(read_xml(z, "ppt/presentation.xml"))
    require(presentation.tag == f"{P} presentation", "unsupported presentation XML")
    slides = presentation.one(P, "sldIdLst").named(P, "sldId")
    require(1 <= number <= len(slides), "slide number does not exist")
    relid = slides[number-1].attrs.get(f"{R} id")
    require(relid is not None, "slide relationship ID is missing")
    root = parse(read_xml(z, "ppt/_rels/presentation.xml.rels"))
    require(root.tag == f"{REL} Relationships", "unsupported relationships XML")
    matches = [n.attrs for n in root.named(REL, "Relationship") if n.attrs.get("Id") == relid]
    require(len(matches) == 1, "slide relationship missing or ambiguous")
    rel = matches[0]
    require(rel.get("Type") == f"{R}/slide" and rel.get("TargetMode", "Internal") == "Internal",
            "expected an internal slide relationship")
    target = rel.get("Target", "")
    require("\\" not in target and "%" not in target and not any(p in (".", "..") for p in target.split("/")),
            "unsupported slide target")
    path = target[1:] if target.startswith("/") else posixpath.join("ppt", target)
    require(bool(SLIDE.fullmatch(path)), "unsupported slide part name")
    return path


def shapes(raw):
    slide = parse(raw)
    require(slide.tag == f"{P} sld", "unsupported slide XML")
    tree = slide.one(P, "cSld").one(P, "spTree")
    return [child for child in tree.children if child.tag in SHAPE_PROPS]


# Count IDs of other top-level objects as well, even when they cannot be edited.
SHAPE_PROPS = {
    f"{P} sp": "nvSpPr",
    f"{P} graphicFrame": "nvGraphicFramePr",
    f"{P} pic": "nvPicPr",
    f"{P} cxnSp": "nvCxnSpPr",
    f"{P} grpSp": "nvGrpSpPr",
    f"{P} contentPart": "nvContentPartPr",
}
TABLE_TYPE = "http://schemas.openxmlformats.org/drawingml/2006/table"


def shape_id(shape):
    info = shape.one(P, SHAPE_PROPS[shape.tag]).one(P, "cNvPr")
    sid = info.attrs.get("id", "")
    require(re.fullmatch(r"[0-9]{1,10}", sid) is not None and 0 < int(sid) <= 4294967295,
            "unsupported top-level shape ID")
    return str(int(sid)), info.attrs.get("name", "")


def at(items, index, label):
    require(index is not None and 1 <= index <= len(items), f"{label} is out of range")
    return items[index - 1]


def require_pair(first, second, label):
    require((first is None) == (second is None), f"{label} must be supplied together")


def table_rows(shape):
    data = shape.one(A, "graphic").one(A, "graphicData")
    require(data.attrs.get("uri") == TABLE_TYPE, "graphic frame is not a supported table")
    table = data.one(A, "tbl")
    count = len(table.one(A, "tblGrid").named(A, "gridCol"))
    rows = [row.named(A, "tc") for row in table.named(A, "tr")]
    require(count > 0 and bool(rows) and all(len(row) == count for row in rows),
            "table rows do not match the physical cell grid")
    # Refuse an entire merged grid. Even contradictory or missing merge flags
    # on a covered neighbor cannot let us patch text that isn't visible.
    require(all(all(cell.attrs.get(k, "1") == "1" for k in ("rowSpan", "gridSpan")) and
                all(cell.attrs.get(k, "0") in {"0", "false"} for k in ("hMerge", "vMerge"))
                for row in rows for cell in row), "tables containing merged cells are not supported")
    return rows


def cell_body(cell):
    return cell.one(A, "txBody")


def body_for(shape, row, column):
    require_pair(row, column, "row and column")
    if shape.tag == f"{P} sp":
        require(row is None, "row and column apply only to a table")
        return shape.one(P, "txBody")
    require(shape.tag == f"{P} graphicFrame", "grouped or non-text shapes are not supported")
    require(row is not None, "a table requires an explicit row and column")
    rows = table_rows(shape)
    return cell_body(at(at(rows, row, "row"), column, "column"))


def paragraphs(body):
    require(all(n.tag in {f"{A} bodyPr", f"{A} lstStyle", f"{A} p"} for n in body.children),
            "unexpected text body markup")
    return body.named(A, "p")


def literal_runs(para):
    require(all(n.tag in {f"{A} pPr", f"{A} r", f"{A} endParaRPr"} for n in para.children),
            "paragraphs with fields, breaks or non-literal runs are not supported")
    return para.named(A, "r")


def run_text(run):
    require(all(n.tag in {f"{A} t", f"{A} rPr"} for n in run.children),
            "unexpected text run markup")
    node = run.one(A, "t")
    require(not node.children, "nested text markup is not supported")
    return node


def text_node(body, paragraph=None, run=None):
    require_pair(paragraph, run, "paragraph and run")
    paras = paragraphs(body)
    if paragraph is None:
        require(len(paras) == 1, "multiple or missing paragraphs; select a paragraph and run explicitly")
        runs = literal_runs(paras[0])
        require(len(runs) == 1, "multiple or missing runs; select a paragraph and run explicitly")
        return run_text(runs[0])
    return run_text(at(literal_runs(at(paras, paragraph, "paragraph")), run, "run"))


def text_range(raw, node):
    quote = 0
    for i in range(node.start, min(node.end, node.start + 2048)):
        ch = raw[i]
        if quote:
            if ch == quote:
                quote = 0
        elif ch in (34, 39):
            quote = ch
        elif ch == 62:
            require(raw[i-1] != 47 and raw[node.end:node.end+2] == b"</" and
                    b"<" not in raw[i+1:node.end], "only a literal non-self-closing text node is supported")
            return i + 1, node.end
    raise ValueError("could not locate the literal run byte range")


def find_text(raw, target, paragraph=None, run=None, row=None, column=None):
    matches = [shape for shape in shapes(raw) if shape_id(shape)[0] == str(target)]
    require(len(matches) == 1, "shape ID missing, not top-level, or ambiguous")
    body = body_for(matches[0], row, column)
    return text_node(body, paragraph, run)


def validated_text(value, label):
    require(0 < len(value) <= TEXT_LIMIT and value == value.strip() and
            not any(ord(c) < 32 or 0xD800 <= ord(c) <= 0xDFFF or ord(c) in (0xFFFE, 0xFFFF) for c in value),
            f"{label} must be nonempty single-line XML text with no outer whitespace")
    return value


def eligible_runs(body, raw):
    for para_index, para in enumerate(paragraphs(body), 1):
        try:
            runs = literal_runs(para)
        except ValueError:
            continue
        for run_index, run in enumerate(runs, 1):
            try:
                node = run_text(run)
                text_range(raw, node)
                value = validated_text("".join(node.value), "current value")
            except ValueError:
                continue
            yield {"paragraph": para_index, "run": run_index, "text": value}


def inspect(path, slide, details=False):
    with ZipFile(path) as source:
        members(source)
        raw = read_xml(source, slide_part(source, slide))
        found = []
        entries = []
        indexed = [(shape_id(shape), shape) for shape in shapes(raw)]
        counts = Counter(sid for (sid, _name), _shape in indexed)
        for (sid, name), shape in indexed:
            if sid is None or not sid.isascii() or not sid.isdecimal() or counts[sid] != 1:
                continue
            if shape.tag == f"{P} sp":
                try:
                    body = body_for(shape, None, None)
                    if details:
                        entries.extend({"shape_id": sid, "name": name, **item}
                                       for item in eligible_runs(body, raw))
                    node = text_node(body)
                    text_range(raw, node)
                    current = validated_text("".join(node.value), "current value")
                    found.append({"shape_id": sid, "name": name, "text": current})
                except ValueError:
                    continue
            elif details and shape.tag == f"{P} graphicFrame":
                try:
                    rows = table_rows(shape)
                except ValueError:
                    continue
                for row_index, row in enumerate(rows, 1):
                    for column_index, cell in enumerate(row, 1):
                        try:
                            entries.extend({"shape_id": sid, "name": name, "row": row_index,
                                            "column": column_index, **item}
                                           for item in eligible_runs(cell_body(cell), raw))
                        except ValueError:
                            continue
        result = {"slide": slide, "eligible_shapes": found}
        if details:
            result["eligible_runs"] = entries
        return result


def patch(source_path, output, slide, shape, expected, new_value, *, paragraph=None,
          run=None, row=None, column=None):
    selectors = {"paragraph": paragraph, "run": run, "row": row, "column": column}
    expected = validated_text(expected, "expected value")
    new_value = validated_text(new_value, "replacement")
    require(expected != new_value, "replacement is identical to the expected value")
    require(not os.path.lexists(output), "output already exists")
    temp = None
    try:
        with ZipFile(source_path) as source:
            infos = members(source)
            part = slide_part(source, slide)
            raw = read_xml(source, part)
            node = find_text(raw, shape, **selectors)
            require("".join(node.value) == expected, "expected text does not match; no output written")
            begin, end = text_range(raw, node)
            encoded = escape(new_value).encode("utf-8")
            updated = raw[:begin] + encoded + raw[end:]
            require("".join(find_text(updated, shape, **selectors).value) == new_value,
                    "replacement could not be verified")
            fd, name = tempfile.mkstemp(prefix=".astra-pptx-", suffix=".zip", dir=output.parent)
            os.close(fd)
            temp = Path(name)
            with ZipFile(temp, "w") as staged:
                staged.comment = source.comment
                for entry in infos:
                    if entry.filename == part:
                        staged.writestr(copy(entry), updated)
                    else:
                        with source.open(entry) as inp, staged.open(copy(entry), "w") as dst:
                            shutil.copyfileobj(inp, dst, length=1024 * 1024)
            with ZipFile(temp) as checked:
                require(checked.namelist() == source.namelist(), "staged member inventory changed")
                for entry in infos:
                    original = updated if entry.filename == part else source.read(entry)
                    require(checked.read(entry.filename) == original, "staged member verification failed")
            os.link(temp, output)   # Atomic creation. Fails rather than overwriting a racing writer.
            return {"slide": slide, "shape_id": shape, "changed_part": part,
                    "unchanged_parts": len(infos) - 1, "output": str(output),
                    **{key: value for key, value in selectors.items() if value is not None}}
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    read = sub.add_parser("list", help="list eligible shapes and exact current text")
    edit = sub.add_parser("patch", help="apply one exact replacement to a new file")
    for item in (read, edit):
        item.add_argument("input", type=Path)
        item.add_argument("--slide", type=int, required=True, help="one-based slide order")
    read.add_argument("--details", action="store_true",
                      help="include explicit paragraph/run and table-cell selectors")
    edit.add_argument("output", type=Path)
    edit.add_argument("--paragraph", type=int, help="one-based paragraph within the shape or cell")
    edit.add_argument("--run", type=int, help="one-based literal run within the paragraph")
    edit.add_argument("--row", type=int, help="one-based physical table row")
    edit.add_argument("--column", type=int, help="one-based physical table column")
    edit.add_argument("--shape-id", type=int, required=True)
    edit.add_argument("--expect", required=True)
    edit.add_argument("--replace", required=True)
    args = parser.parse_args()
    try:
        require(args.input.suffix.lower() == ".pptx", "input must be .pptx")
        if args.command == "list":
            result = inspect(args.input, args.slide, args.details)
        else:
            require(args.output.suffix.lower() == ".pptx", "output must be .pptx")
            result = patch(args.input, args.output, args.slide, args.shape_id, args.expect, args.replace,
                           paragraph=args.paragraph, run=args.run, row=args.row, column=args.column)
    except (ValueError, OSError, KeyError, RuntimeError, NotImplementedError, BadZipFile, expat.ExpatError) as err:
        print(f"Refused: {err}", file=sys.stderr)
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
