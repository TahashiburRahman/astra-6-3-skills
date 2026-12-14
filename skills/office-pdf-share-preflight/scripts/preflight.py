#!/usr/bin/env python3
"""Report a bounded set of pre-share signals; never emit recovered content."""
import argparse
from collections import Counter
import json
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import re

WORD = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
SHEET = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
CORE = "http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
DC = "http://purl.org/dc/elements/1.1/"
THREAD = "http://schemas.microsoft.com/office/spreadsheetml/2018/threadedcomments"
CONTENT = "http://schemas.openxmlformats.org/package/2006/content-types"
MAX_FILE = 32 * 1024 * 1024
MAX_XML = 4 * 1024 * 1024
MAX_SELECTED = 32 * 1024 * 1024
MAX_EXPANDED = 256 * 1024 * 1024
MAX_MEMBERS = 2000


class Unsupported(ValueError):
    """A short, fixed diagnostic, never incorporating document fields."""


def read_xml(z, name, budget):
    info = z.getinfo(name)
    if info.file_size > MAX_XML or info.file_size > budget[0]:
        raise Unsupported("Office XML inspection limit exceeded")
    budget[0] -= info.file_size
    data = z.read(info)
    # Accept only UTF-8 to make the lexical DTD check encoding-independent.
    text = data.decode("utf-8-sig")
    if "\x00" in text or re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b", text, re.I):
        raise Unsupported("unsupported XML declaration or encoding")
    return ET.fromstring(text)


def scan_office(path, ext):
    expected = "word/document.xml" if ext == ".docx" else "xl/workbook.xml"
    office_type = (
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"
        if ext == ".docx" else
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"
    )
    budget = [MAX_SELECTED]
    hits = Counter()
    with ZipFile(path) as z:
        infos = z.infolist()
        if len(infos) > MAX_MEMBERS or sum(p.file_size for p in infos) > MAX_EXPANDED:
            raise Unsupported("Office archive limits exceeded")
        lower = set()
        names = set()
        for info in infos:
            name = info.filename
            folded = name.casefold()
            if (folded in lower or name.startswith("/") or "\\" in name
                    or ".." in PurePosixPath(name).parts or info.flag_bits & 1):
                raise Unsupported("unsafe or encrypted Office archive")
            if "vbaproject" in folded or folded.startswith("_xmlsignatures/"):
                raise Unsupported("signed or macro-enabled Office archive unsupported")
            lower.add(folded)
            names.add(name)
        types = read_xml(z, "[Content_Types].xml", budget)
        if types.tag != f"{{{CONTENT}}}Types" or not any(
            item.attrib.get("PartName") == "/" + expected
            and item.attrib.get("ContentType") == office_type
            for item in types
        ):
            raise Unsupported("not a supported DOCX or XLSX package")
        if expected not in names:
            raise Unsupported("required Office source member missing")
        if "docProps/core.xml" in names:
            core = read_xml(z, "docProps/core.xml", budget)
            for tag in (f"{{{DC}}}creator", f"{{{CORE}}}lastModifiedBy"):
                hits["office_author_fields"] += sum(
                    bool((x.text or "").strip()) for x in core.iter(tag)
                )
        if ext == ".docx":
            for name in sorted(names):
                if name == expected or re.fullmatch(r"word/(?:header|footer)\d+\.xml|word/(?:footnotes|endnotes|comments)\.xml", name):
                    root = read_xml(z, name, budget)
                    hits["word_comments"] += sum(1 for _ in root.iter(f"{{{WORD}}}comment"))
                    for kind in ("ins", "del", "moveFrom", "moveTo", "pPrChange", "rPrChange",
                                 "tblPrChange", "trPrChange", "tcPrChange", "sectPrChange"):
                        hits["word_revision_markers"] += sum(1 for _ in root.iter(f"{{{WORD}}}{kind}"))
        else:
            workbook = read_xml(z, expected, budget)
            if workbook.tag != f"{{{SHEET}}}workbook":
                raise Unsupported("unsupported workbook XML")
            for x in workbook.iter(f"{{{SHEET}}}sheet"):
                state = x.attrib.get("state")
                if state in ("hidden", "veryHidden"):
                    hits["excel_hidden_sheets"] += 1
            for name in sorted(names):
                if re.fullmatch(r"xl/comments(?:/comment|)(?:\d+)?\.xml", name):
                    hits["excel_comments"] += sum(1 for _ in read_xml(z, name, budget).iter(f"{{{SHEET}}}comment"))
                elif re.fullmatch(r"xl/threadedComments/threadedComment\d+\.xml", name):
                    root = read_xml(z, name, budget)
                    hits["excel_comments"] += sum(1 for node in root.iter() if node.tag in (
                        f"{{{THREAD}}}threadedComment", f"{{{THREAD}}}ThreadedComment"))
    return hits


def scan_pdf(path):
    try:
        from pypdf import PdfReader, __version__
        if __version__ != "7.3.1":
            raise Unsupported("PDF inspection needs the tested pypdf 7.3.1")
    except ImportError:
        raise Unsupported("PDF inspection needs local pypdf 7.3.1") from None
    hits = Counter()
    with path.open("rb") as handle:
        reader = PdfReader(handle, strict=True)
        if reader.is_encrypted:
            raise Unsupported("encrypted PDF unsupported")
        if len(reader.pages) > 500:
            raise Unsupported("PDF page limit exceeded")
        if reader.metadata and reader.metadata.get("/Author"):
            hits["pdf_author_fields"] += 1
        if "/Metadata" in reader.root_object:
            hits["pdf_catalog_metadata_streams"] += 1
        seen = 0
        for page in reader.pages:
            references = page.get("/Annots")
            if references is None:
                continue
            for ref in references.get_object():
                seen += 1
                if seen > 4000:
                    raise Unsupported("PDF annotation limit exceeded")
                subtype = ref.get_object().get("/Subtype")
                if subtype == "/Redact":
                    hits["pdf_pending_redaction_annotations"] += 1
                elif subtype in ("/Text", "/FreeText", "/Highlight", "/Stamp", "/FileAttachment"):
                    hits["pdf_review_annotations"] += 1
    return hits


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    path = parser.parse_args().input
    ext = path.suffix.casefold()
    # Parsing libraries may write malformed-document warnings containing field
    # values. Suppress those diagnostics at the command-line privacy boundary.
    import contextlib
    import io
    import logging
    logging.disable(logging.CRITICAL)
    try:
        if ext not in (".docx", ".xlsx", ".pdf"):
            raise Unsupported("unsupported input format")
        if not path.is_file() or path.stat().st_size > MAX_FILE:
            raise Unsupported("input is missing or exceeds the file limit")
        with contextlib.redirect_stderr(io.StringIO()):
            hits = scan_pdf(path) if ext == ".pdf" else scan_office(path, ext)
    except Unsupported as err:
        print(json.dumps({"status": "not_scanned", "reason": str(err)}))
        return 2
    except Exception:
        print(json.dumps({"status": "not_scanned", "reason": "malformed or unsupported file"}))
        return 2
    findings = dict(sorted((k, count) for k, count in hits.items() if count))
    status = "review" if findings else "no_supported_signal_seen"
    print(json.dumps({"status": status, "findings": findings, "clearance": False}))
    return int(bool(findings))


if __name__ == "__main__":
    raise SystemExit(main())
