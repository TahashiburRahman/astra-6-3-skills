#!/usr/bin/env python3
"""Offline merging, selection, rotation, and text extraction for plain PDFs."""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import urlsplit

try:
    from pypdf import PdfReader, PdfWriter, __version__
    from pypdf.errors import PdfReadError
    from pypdf.generic import (
        ArrayObject, BooleanObject, DictionaryObject, FloatObject,
        IndirectObject, NameObject, NumberObject, TextStringObject,
    )
except ImportError:
    print("PDF toolkit needs pypdf >=7.3.1,<8; see the skill's requirements.", file=sys.stderr)
    raise SystemExit(2)


def supports_pypdf(version):
    """Accept the supported stable 7.x line from the security floor onward."""
    match = re.fullmatch(r"7\.(\d+)\.(\d+)(?:\.post\d+)?", version)
    return bool(match and (int(match[1]), int(match[2])) >= (3, 1))

if not supports_pypdf(__version__):
    print("PDF toolkit needs pypdf >=7.3.1,<8.", file=sys.stderr)
    raise SystemExit(2)


MAX_BYTES = 96 * 1024 * 1024
MAX_PAGES = 500
MAX_FILES = 32
MAX_TEXT = 8 * 1024 * 1024
MAX_LINKS = 256
PAGE_RANGE = re.compile(r"[1-9][0-9]{0,3}(?:-[1-9][0-9]{0,3})?")
# This is a page-only workflow, not a format-preserving whole-document editor.
UNSUPPORTED_CATALOG = (
    "/AcroForm", "/Perms", "/Names", "/OpenAction", "/AA", "/Collection",
    "/OCProperties", "/StructTreeRoot", "/Outlines", "/PageLabels", "/AF", "/URI",
)


def numeric(value):
    if not isinstance(value, (NumberObject, FloatObject)) or not math.isfinite(float(value)):
        raise ValueError("a web-link annotation contains invalid geometry or styling")
    return type(value)(value)


def numbers(arr, lo, hi):
    if not isinstance(arr, ArrayObject) or not lo <= len(arr) <= hi:
        raise ValueError("a web-link annotation contains invalid geometry or styling")
    return ArrayObject([numeric(x) for x in arr])


def link_action(action):
    if (not isinstance(action, DictionaryObject)
            or set(action) - {"/Type", "/S", "/URI", "/IsMap"}
            or action.get("/S") != "/URI"
            or action.get("/Type", "/Action") != "/Action"):
        raise ValueError("only simple absolute HTTP(S) URI link actions are supported")
    target = action.get("/URI")
    if (not isinstance(target, TextStringObject) or not 1 <= len(target) <= 4096
            or any(not 33 <= ord(c) <= 126 or c == "\\" for c in target)
            or not target.lower().startswith(("http://", "https://"))):
        raise ValueError("only simple absolute HTTP(S) URI link actions are supported")
    try:
        parsed = urlsplit(target)
        if not parsed.hostname or not parsed.netloc or parsed.username is not None:
            raise ValueError
        parsed.port
    except ValueError:
        raise ValueError("only simple absolute HTTP(S) URI link actions are supported") from None
    if "/IsMap" in action:
        flag = action.get("/IsMap")
        if not isinstance(flag, BooleanObject) or flag.value:
            raise ValueError("mapped web-link actions are not supported")
    copy = DictionaryObject({NameObject("/S"): NameObject("/URI"),
                             NameObject("/URI"): TextStringObject(target)})
    if "/Type" in action:
        copy[NameObject("/Type")] = NameObject("/Action")
    if "/IsMap" in action:
        copy[NameObject("/IsMap")] = BooleanObject(False)
    return copy


def border_style(value):
    if (not isinstance(value, DictionaryObject)
            or set(value) - {"/Type", "/W", "/S", "/D"}
            or value.get("/Type", "/Border") != "/Border"):
        raise ValueError("unsupported web-link border style")
    style = DictionaryObject()
    for key, prop in value.items():
        if key == "/Type":
            result = NameObject("/Border")
        elif key == "/S":
            if not isinstance(prop, NameObject) or prop not in ("/S", "/D", "/B", "/I", "/U"):
                raise ValueError("unsupported web-link border style")
            result = NameObject(prop)
        elif key == "/W":
            result = numeric(prop)
        else:
            result = numbers(prop, 0, 32)
        style[NameObject(key)] = result
    return style


def web_links(page):
    """Return only safe, rebuilt passive annotations; never clone an input action."""
    if "/Annots" not in page:
        return []
    annotations = page["/Annots"]
    if not isinstance(annotations, ArrayObject) or len(annotations) > MAX_LINKS:
        raise ValueError("unsupported or too many page annotations")
    result = []
    for reference in annotations:
        link = reference.get_object()
        if (not isinstance(link, DictionaryObject)
                or link.get("/Subtype") != "/Link"
                or link.get("/Type", "/Annot") != "/Annot"
                or set(link) - {"/Type", "/Subtype", "/Rect", "/A", "/P", "/Border",
                                "/F", "/H", "/C", "/BS", "/QuadPoints", "/Contents", "/NM", "/M"}):
            raise ValueError("unsupported page annotation; only simple external web links are supported")
        if "/P" in link:
            original_page = link.raw_get("/P")
            if not isinstance(original_page, IndirectObject) or original_page != page.indirect_reference:
                raise ValueError("a web-link annotation points at a different page")
        clean = DictionaryObject({NameObject("/Subtype"): NameObject("/Link"),
                                  NameObject("/A"): link_action(link.get("/A", DictionaryObject()).get_object()),
                                  NameObject("/Rect"): numbers(link.get("/Rect"), 4, 4)})
        for key, val in link.items():
            if key in ("/Subtype", "/A", "/Rect", "/P"):
                continue
            if key == "/Type":
                val = NameObject("/Annot")
            elif key == "/Border":
                if not isinstance(val, ArrayObject) or len(val) not in (3, 4):
                    raise ValueError("unsupported web-link border")
                prefix = [numeric(item) for item in val[:3]]
                if len(val) == 4:
                    prefix.append(numbers(val[3], 0, 32))
                val = ArrayObject(prefix)
            elif key == "/C":
                val = numbers(val, 0, 4)
            elif key == "/QuadPoints":
                val = numbers(val, 8, 256)
                if len(val) % 8:
                    raise ValueError("invalid web-link quad points")
            elif key == "/BS":
                val = border_style(val)
            elif key == "/F":
                if not isinstance(val, NumberObject) or not 0 <= val <= 1023:
                    raise ValueError("unsupported web-link annotation flags")
                val = NumberObject(val)
            elif key == "/H":
                if not isinstance(val, NameObject) or val not in ("/N", "/I", "/O", "/P"):
                    raise ValueError("unsupported web-link highlight mode")
                val = NameObject(val)
            else:
                if not isinstance(val, TextStringObject) or len(val) > 4096:
                    raise ValueError("unsupported web-link annotation text field")
                val = TextStringObject(val)
            clean[NameObject(key)] = val
        result.append(clean)
    return result


def link_fingerprint(x):
    if isinstance(x, DictionaryObject):
        return tuple(sorted((str(k), link_fingerprint(v)) for k, v in x.items()))
    if isinstance(x, ArrayObject):
        return tuple(map(link_fingerprint, x))
    if isinstance(x, BooleanObject):
        return x.value
    return str(x)


def plain_reader(path):
    reader = PdfReader(path, strict=True)
    if reader.is_encrypted:
        raise ValueError("encrypted PDFs are not supported")
    root = reader.trailer["/Root"]
    for field in UNSUPPORTED_CATALOG:
        if field in root:
            label = {"/Outlines": "bookmarks", "/StructTreeRoot": "accessibility tags"}.get(field)
            if label:
                raise ValueError(f"{label} ({field}) cannot be preserved; no output written")
            raise ValueError(f"document-level feature {field} is not supported; no output written")
    if not 1 <= len(reader.pages) <= MAX_PAGES:
        raise ValueError(f"expected 1–{MAX_PAGES} pages per input")
    for page in reader.pages:
        if any(key in page for key in ("/AA", "/AF", "/PresSteps", "/StructParents", "/StructParent")):
            raise ValueError("page-level actions, attachments, and tags are not supported")
        web_links(page)
        if page.rotation % 90:
            raise ValueError("non-quarter-turn source rotation is not supported")
    return reader


def indices(spec, count):
    if spec is None:
        return list(range(count))
    selected = []
    if len(spec) > 4000:
        raise ValueError("page selection too long")
    for part in spec.split(","):
        part = part.strip()
        if not PAGE_RANGE.fullmatch(part):
            raise ValueError("use 1-based pages and ascending ranges, for example 1-3,7")
        ends = list(map(int, part.split("-")))
        start, end = ends[0], ends[-1]
        if not 1 <= start <= end <= count:
            raise ValueError(f"page selection {part} out of bounds for {count} pages")
        selected.extend(range(start - 1, end))
    if len(selected) != len(set(selected)):
        raise ValueError("duplicate selected pages")
    return selected


def fingerprint(page, added_rotation=0):
    contents = page.get_contents()
    stream = b"" if contents is None else contents.get_data()
    boxes = tuple(tuple(str(x) for x in box) for box in (page.mediabox, page.cropbox))
    return (boxes, (page.rotation + added_rotation) % 360, hashlib.sha256(stream).digest(),
            tuple(link_fingerprint(link) for link in web_links(page)))


def prepare(args):
    paths = [Path(s) for s in args.inputs]
    if not 1 <= len(paths) <= MAX_FILES:
        raise ValueError(f"expected 1–{MAX_FILES} inputs")
    if any(not p.is_file() for p in paths):
        raise ValueError("inputs must be regular local files")
    if sum(p.stat().st_size for p in paths) > MAX_BYTES:
        raise ValueError("combined input size exceeds 96 MiB")
    output = Path(args.out)
    suffix = ".txt" if args.command == "extract-text" else ".pdf"
    if output.suffix.lower() != suffix:
        raise ValueError(f"output name must end in {suffix}")
    if os.path.lexists(output):
        raise ValueError("output already exists; choose a fresh path")
    return [plain_reader(path) for path in paths], output


def extract(args, reader, output):
    chosen = indices(args.pages, len(reader.pages))
    blocks = []
    empty = []
    size = 0
    for i in chosen:
        text = (reader.pages[i].extract_text() or "").strip()
        if not text:
            empty.append(i + 1)
        block = f"[Page {i + 1}]\n{text}\n".encode("utf-8")
        size += len(block)
        if size > MAX_TEXT:
            raise ValueError("extracted text exceeds 8 MiB")
        blocks.append(block)
    if len(empty) == len(chosen):
        raise ValueError("no extractable text; scanned PDFs need a separate OCR workflow")
    payload = b"\n".join(blocks)
    with tempfile.TemporaryDirectory(prefix=".astra-pdf-", dir=output.parent) as scratch:
        candidate = Path(scratch) / "result"
        candidate.write_bytes(payload)
        if candidate.read_bytes().decode("utf-8").encode("utf-8") != payload:
            raise ValueError("UTF-8 read-back failed; no output written")
        os.link(candidate, output)
    return {"output": output.name, "source_pages": [i + 1 for i in chosen],
            "pages_without_extractable_text": empty, "verified": "UTF-8 read-back"}


def write_pdf(args, readers, output):
    command = args.command
    if command == "merge":
        planned = [(reader.pages[i], 0)
                   for reader in readers for i in range(len(reader.pages))]
        order = [{"input": n + 1, "source_page": i + 1}
                 for n, reader in enumerate(readers) for i in range(len(reader.pages))]
    else:
        reader = readers[0]
        selection = indices(args.pages, len(reader.pages))
        if command == "split":
            planned = [(reader.pages[i], 0) for i in selection]
            order = [{"input": 1, "source_page": i + 1} for i in selection]
        else:
            selected = set(selection)
            planned = [(page, args.degrees if i in selected else 0)
                       for i, page in enumerate(reader.pages)]
            order = [{"input": 1, "source_page": i + 1} for i in range(len(planned))]

    if len(planned) > MAX_PAGES:
        raise ValueError("output would exceed 500 pages")
    expected = [fingerprint(page, delta) for page, delta in planned]
    writer = PdfWriter()
    for page, delta in planned:
        links = web_links(page)
        new_page = writer.add_page(page, excluded_keys=("/Annots",))
        if delta:
            new_page.rotate(delta)
        for link in links:
            writer.add_annotation(new_page, link)
    with tempfile.TemporaryDirectory(prefix=".astra-pdf-", dir=output.parent) as scratch:
        candidate = Path(scratch) / "result.pdf"
        with candidate.open("xb") as stream:
            writer.write(stream)
        reopened = plain_reader(candidate)
        actual = [fingerprint(page) for page in reopened.pages]
        if actual != expected:
            raise ValueError("page read-back mismatch; no output written")
        os.link(candidate, output)
    return {"output": output.name, "page_count": len(order), "page_order": order,
            "rotations": [rec[1] for rec in expected],
            "external_web_link_counts": [len(rec[3]) for rec in expected],
            "verified": "page order/count by fingerprints, decoded content, boxes, rotation and supported link fields"}


def main():
    policy = ("Only simple absolute HTTP(S) links are preserved, without opening them. "
              "Bookmarks, accessibility tags, internal navigation, other annotations and "
              "unsupported document features are refused instead of silently removed.")
    parser = argparse.ArgumentParser(description=__doc__, epilog=policy)
    operations = parser.add_subparsers(dest="command", required=True)
    for name in ("merge", "split", "rotate", "extract-text"):
        operation = operations.add_parser(name, epilog=policy)
        operation.add_argument("inputs", nargs="+" if name == "merge" else 1, metavar="INPUT")
        operation.add_argument("--out", required=True)
        if name != "merge":
            operation.add_argument("--pages", required=name == "split",
                                   help="1-based selection, e.g. 1-3,7")
        if name == "rotate":
            operation.add_argument("--degrees", required=True, type=int,
                                   choices=(-270, -180, -90, 90, 180, 270),
                                   help="clockwise angle (negative for counterclockwise)")
    args = parser.parse_args()
    try:
        readers, output = prepare(args)
        receipt = extract(args, readers[0], output) if args.command == "extract-text" else write_pdf(args, readers, output)
    except (OSError, ValueError, PdfReadError, KeyError, TypeError, OverflowError, IndexError, RecursionError) as exc:
        print(f"PDF toolkit: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(receipt, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
