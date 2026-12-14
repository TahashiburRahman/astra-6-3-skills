#!/usr/bin/env python3
"""Offline merging, selection, rotation, and text extraction for plain PDFs."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile

try:
    from pypdf import PdfReader, PdfWriter, __version__
    from pypdf.errors import PdfReadError
except ImportError:
    print("PDF toolkit needs pypdf 7.3.1; see the skill's requirements.", file=sys.stderr)
    raise SystemExit(2)

if __version__ != "7.3.1":
    print("PDF toolkit needs the tested pypdf==7.3.1 dependency.", file=sys.stderr)
    raise SystemExit(2)


MAX_BYTES = 96 * 1024 * 1024
MAX_PAGES = 500
MAX_FILES = 32
MAX_TEXT = 8 * 1024 * 1024
PAGE_RANGE = re.compile(r"[1-9][0-9]{0,3}(?:-[1-9][0-9]{0,3})?")
# This is a page-only workflow, not a format-preserving whole-document editor.
UNSUPPORTED_CATALOG = (
    "/AcroForm", "/Perms", "/Names", "/OpenAction", "/AA", "/Collection",
    "/OCProperties", "/StructTreeRoot", "/Outlines", "/PageLabels", "/AF",
)


def plain_reader(path):
    reader = PdfReader(path, strict=True)
    if reader.is_encrypted:
        raise ValueError("encrypted PDFs are not supported")
    root = reader.trailer["/Root"]
    for field in UNSUPPORTED_CATALOG:
        if field in root:
            raise ValueError(f"document-level feature {field} is not supported")
    if not 1 <= len(reader.pages) <= MAX_PAGES:
        raise ValueError(f"expected 1–{MAX_PAGES} pages per input")
    for page in reader.pages:
        if any(key in page for key in ("/Annots", "/AA", "/AF", "/PresSteps")):
            raise ValueError("annotated pages and page-level actions are not supported")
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
    return boxes, (page.rotation + added_rotation) % 360, hashlib.sha256(stream).digest()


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
        new_page = writer.add_page(page)
        if delta:
            new_page.rotate(delta)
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
            "verified": "page count/order by fingerprints, decoded content, media/crop boxes and rotation"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    operations = parser.add_subparsers(dest="command", required=True)
    for name in ("merge", "split", "rotate", "extract-text"):
        operation = operations.add_parser(name)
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
