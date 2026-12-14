#!/usr/bin/env python3
"""Apply typed, preconditioned edits to existing literal XLSX cells, offline."""
from decimal import Decimal
import argparse
import copy
import json
import os
from pathlib import Path
import posixpath
import re
import tempfile
from xml.dom import Node, minidom
from xml.parsers.expat import ExpatError
from zipfile import ZipFile, BadZipFile

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
DOCREL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKGREL = "http://schemas.openxmlformats.org/package/2006/relationships"
XML = "http://www.w3.org/XML/1998/namespace"
REF = re.compile(r"([A-Z]{1,3})([1-9][0-9]{0,6})\Z")
NUM = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?\Z")
LIMIT = 192 * 1024 * 1024

def need(condition, message):
    if not condition:
        raise ValueError(message)

def children(node, tag=None, ns=MAIN):
    return [child for child in node.childNodes if child.nodeType == Node.ELEMENT_NODE
            and (tag is None or (child.localName == tag and child.namespaceURI == ns))]

def only(node, tag, optional=False, ns=MAIN):
    found = children(node, tag, ns)
    need(len(found) == 1 or (optional and not found), f"expected one {tag}")
    return found[0] if found else None

def xml(archive, part, ns, tag):
    raw = archive.read(part)
    text = raw.decode("utf-8-sig")
    need(not re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b", text, re.I), "DTD/entity declarations forbidden")
    doc = minidom.parseString(raw)
    root = doc.documentElement
    need(root.localName == tag and root.namespaceURI == ns, f"unexpected XML part: {part}")
    return doc, root

def plain(node):
    need(not children(node), "expected simple text node")
    return "".join(c.data for c in node.childNodes
                   if c.nodeType in (Node.TEXT_NODE, Node.CDATA_SECTION_NODE))

def cell_text(node):
    direct = children(node, "t")
    runs = children(node, "r")
    need(not (direct and runs) and len(direct) < 2, "ambiguous rich text")
    if direct:
        return plain(direct[0])
    return "".join(plain(only(run, "t")) for run in runs)

def val_numeric(text):
    need(len(text) <= 1024 and NUM.fullmatch(text), "invalid number")
    value = Decimal(text)
    need(value.is_finite() and (not value or -324 <= value.adjusted() <= 308),
         "number outside supported spreadsheet range")
    return value

def typed(obj):
    need(isinstance(obj, dict) and set(obj) == {"type", "value"}, "invalid typed value")
    t, v = obj['type'], obj['value']
    if t == "string":
        need(isinstance(v, str) and len(v.encode("utf-16-le")) <= 65534, "invalid text")
        need(all(ord(c) in (9, 10, 13) or 32 <= ord(c) <= 0xD7FF or
                 0xE000 <= ord(c) <= 0xFFFD or 0x10000 <= ord(c) <= 0x10FFFF for c in v),
             "invalid XML characters")
        # Do not interpret or generate Excel's ST_Xstring escape convention.
        need(not re.search(r"_x[0-9a-fA-F]{4}_", v), "Excel escaped-string tokens unsupported")
    elif t == "number":
        need(type(v) is int or type(v) is Decimal, "expected JSON number")
        v = val_numeric(str(v))
    elif t == "boolean":
        need(type(v) is bool, "expected JSON boolean")
    elif t == "blank":
        need(v is None, "blank must be null")
    else:
        raise ValueError("unsupported value type")
    return t, v

def reference(value):
    match = REF.fullmatch(value) if isinstance(value, str) else None
    need(match is not None, "expected a canonical A1 cell reference")
    col = 0
    for c in match[1]:
        col = col * 26 + ord(c) - 64
    need(col <= 16384 and int(match[2]) <= 1048576, "cell outside spreadsheet")

def read_value(cell, shared):
    need(not children(cell, "f"), "cannot change formula cells")
    need(not cell.hasAttribute("cm") and not cell.hasAttribute("vm"), "cell metadata unsupported")
    need(all(c.namespaceURI == MAIN and c.localName in {"v", "is", "extLst"} for c in children(cell)),
         "unsupported cell content")
    t = cell.getAttribute("t")
    v = only(cell, "v", optional=True)
    inline = only(cell, "is", optional=True)
    if t == "inlineStr":
        need(v is None and inline is not None, "invalid inline text")
        value = cell_text(inline)
        return typed({"type": "string", "value": value})
    need(inline is None, "unexpected inline data")
    if v is None or (t in {"", "n"} and not plain(v)):
        need(t in {"", "n"}, "literal value missing")
        return "blank", None
    literal = plain(v)
    if t == "s":
        need(re.fullmatch(r"[0-9]{1,9}", literal) and int(literal) < len(shared),
             "invalid shared-string index")
        return typed({"type": "string", "value": cell_text(shared[int(literal)])})
    if t == "b":
        need(literal in {"0", "1"}, "invalid boolean cell")
        return "boolean", literal == "1"
    if t in {"", "n"}:
        return "number", val_numeric(literal)
    raise ValueError(f"unsupported source cell type: {t}")

def replace(cell, kind, value):
    doc = cell.ownerDocument
    for child in children(cell, "v") + children(cell, "is"):
        cell.removeChild(child).unlink()
    if cell.hasAttribute("t"):
        cell.removeAttribute("t")
    if kind == "blank":
        return
    def new(local):
        prefix = f"{cell.prefix}:" if cell.prefix else ""
        return doc.createElementNS(MAIN, prefix + local)
    if kind == "string":
        cell.setAttribute("t", "inlineStr")
        element = new("is")
        inner = new("t")
        inner.setAttributeNS(XML, "xml:space", "preserve")
        inner.appendChild(doc.createTextNode(value))
        element.appendChild(inner)
    else:
        element = new("v")
        if kind == "boolean":
            cell.setAttribute("t", "b")
            literal = "1" if value else "0"
        else:
            cell.setAttribute("t", "n")
            literal = str(value)
        element.appendChild(doc.createTextNode(literal))
    extension = only(cell, "extLst", optional=True)
    if extension is None:
        cell.appendChild(element)
    else:
        cell.insertBefore(element, extension)

def member_name(name):
    need(bool(name) and not name.startswith("/") and "\\" not in name and
         all(s not in {"", ".", ".."} for s in name.rstrip("/").split("/")),
         "unsupported ZIP member path")
    return name.rstrip("/")

def target(owner, value):
    need(bool(value) and not re.search(r"[\\%?#:\x00-\x20]", value),
         "unsupported relationship target")
    name = value[1:] if value.startswith("/") else posixpath.join(posixpath.dirname(owner), value)
    need(name == posixpath.normpath(name), "noncanonical relationship target")
    return member_name(name)

def relationship_map(archive, part):
    if part:
        parent, leaf = posixpath.split(part)
        relpath = posixpath.join(parent, "_rels", leaf + ".rels")
    else:
        relpath = "_rels/.rels"
    _, root = xml(archive, relpath, PKGREL, "Relationships")
    rels = {}
    for relation in children(root, "Relationship", PKGREL):
        rid = relation.getAttribute("Id")
        need(bool(rid) and rid not in rels, "duplicate or empty relationship ID")
        rels[rid] = relation
    return rels

def rel_target(owner, relation, expected_type):
    need(relation.getAttribute("Type") == DOCREL + "/" + expected_type and
         relation.getAttribute("TargetMode") in ("", "Internal"), "relationship is not supported internal data")
    return target(owner, relation.getAttribute("Target"))

def unique_rel(rels, expected_type, optional=False):
    candidates = [r for r in rels.values()
                  if r.getAttribute("Type") == DOCREL + "/" + expected_type]
    need(len(candidates) == 1 or (optional and not candidates),
         f"expected one {expected_type} relationship")
    return candidates[0] if candidates else None

def parse_manifest(path):
    def no_duplicates(pairs):
        result = {}
        for key, value in pairs:
            need(key not in result, "duplicate JSON key")
            result[key] = value
        return result
    data = json.loads(Path(path).read_text(encoding="utf-8"), parse_float=Decimal,
                      object_pairs_hook=no_duplicates)
    need(isinstance(data, dict) and set(data) == {"edits"} and
         isinstance(data["edits"], list) and 0 < len(data["edits"]) <= 10000,
         "expected a nonempty edits array")
    edits = {}
    for change in data["edits"]:
        need(isinstance(change, dict) and set(change) == {"sheet", "cell", "expected", "replace"},
             "invalid change")
        sheet, coord = change["sheet"], change["cell"]
        need(isinstance(sheet, str) and bool(sheet), "missing sheet name")
        reference(coord)
        old, new = typed(change["expected"]), typed(change["replace"])
        slots = edits.setdefault(sheet, {})
        need(coord not in slots, "duplicate cell edit")
        slots[coord] = (old, new)
    return edits

def apply(infile, manifest, outfile):
    infile, outfile = Path(infile), Path(outfile)
    need(not os.path.lexists(outfile), "output already exists")
    edits = parse_manifest(manifest)
    temp = None
    try:
        with ZipFile(infile) as archive:
            infos, names = archive.infolist(), set()
            need(sum(info.file_size for info in infos) <= LIMIT, "workbook too large")
            for info in infos:
                key = member_name(info.filename).casefold()
                need(key not in names, "duplicate ZIP member")
                names.add(key)
                need(not info.flag_bits & 1, "encrypted ZIP members unsupported")
            need(not any(parts.startswith("_xmlsignatures/") for parts in names),
                 "digitally signed workbook unsupported")
            workbook = rel_target("", unique_rel(relationship_map(archive, ""), "officeDocument"),
                                  "officeDocument")
            _, workbook_xml = xml(archive, workbook, MAIN, "workbook")
            wij = relationship_map(archive, workbook)
            shared_rel = unique_rel(wij, "sharedStrings", optional=True)
            shared = []
            if shared_rel is not None:
                _, root = xml(archive, rel_target(workbook, shared_rel, "sharedStrings"), MAIN, "sst")
                shared = children(root, "si")
            available = {}
            worksheet_paths = set()
            for sheet in children(only(workbook_xml, "sheets"), "sheet"):
                label = sheet.getAttribute("name")
                need(label and label.casefold() not in available, "ambiguous workbook sheet names")
                rid = sheet.getAttributeNS(DOCREL, "id")
                need(rid in wij, "missing sheet relationship")
                relation = wij[rid]
                part = None
                if relation.getAttribute("Type") == DOCREL + "/worksheet":
                    part = rel_target(workbook, relation, "worksheet")
                    need(part not in worksheet_paths, "multiple sheets alias a worksheet")
                    worksheet_paths.add(part)
                available[label.casefold()] = label, part
            changes = {}
            for label, slots in edits.items():
                need(label.casefold() in available and available[label.casefold()][0] == label and
                     available[label.casefold()][1] is not None, f"worksheet not found: {label}")
                part = available[label.casefold()][1]
                doc, root = xml(archive, part, MAIN, "worksheet")
                known = {}
                for row in children(only(root, "sheetData"), "row"):
                    for cell in children(row, "c"):
                        coord = cell.getAttribute("r")
                        if coord in slots:
                            need(coord not in known, f"duplicate cell: {label}!{coord}")
                            known[coord] = cell
                for coord, (old, new) in slots.items():
                    need(coord in known, f"cell not found: {label}!{coord}")
                    need(read_value(known[coord], shared) == old, f"stale expected value at {label}!{coord}")
                    if old != new:
                        replace(known[coord], *new)
                if any(old != new for old, new in slots.values()):
                    changes[part] = doc.toxml(encoding="utf-8").replace(b"\r", b"&#13;")
            with tempfile.NamedTemporaryFile(prefix=".xlsx-patch-", dir=outfile.parent, delete=False) as f:
                temp = Path(f.name)
            with ZipFile(temp, "w") as result:
                result.comment = archive.comment
                for info in infos:
                    data = changes.get(info.filename)
                    if data is None:
                        data = archive.read(info)
                    result.writestr(copy.copy(info), data)
        os.link(temp, outfile)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input")
    p.add_argument("manifest")
    p.add_argument("output")
    a = p.parse_args()
    try:
        apply(a.input, a.manifest, a.output)
    except (ValueError, KeyError, OSError, BadZipFile, ExpatError, ArithmeticError, RuntimeError) as exc:
        p.exit(2, f"Patch refused: {exc}\n")

if __name__ == "__main__":
    main()
