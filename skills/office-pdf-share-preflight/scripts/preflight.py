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
EXTENDED = "http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
CUSTOM = "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties"
PRESENT = "http://schemas.openxmlformats.org/presentationml/2006/main"
DRAW = "http://schemas.openxmlformats.org/drawingml/2006/main"
PPT_MODERN = "http://schemas.microsoft.com/office/powerpoint/2018/8/main"
SCOPE_NOTICE = "Limited checks only. No detected signal is not evidence of safe sharing or redaction. Review the copy in the native document inspector."
OFFICE_KIND = {
    ".docx": ("word/document.xml", "wordprocessingml.document"),
    ".xlsx": ("xl/workbook.xml", "spreadsheetml.sheet"),
    ".pptx": ("ppt/presentation.xml", "presentationml.presentation"),
}
REVIEW_SUBTYPES = {
    "/Text", "/FreeText", "/Highlight", "/StrikeOut", "/Underline", "/Squiggly",
    "/Line", "/Square", "/Circle", "/Polygon", "/PolyLine", "/Ink",
    "/Stamp", "/FileAttachment", "/Caret",
}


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


W = f"{{{WORD}}}"
MALFORMED = object()
MAX_STYLE_CHAIN = 64


def word_value(node, path, decode):
    """Read one optional property, distinguishing absent from invalid."""
    matches = node.findall(path)
    if not matches:
        return None
    return decode(matches[0]) if len(matches) == 1 else MALFORMED


def word_onoff(value):
    if value in ("true", "1", "on"):
        return True
    if value in ("false", "0", "off"):
        return False
    return MALFORMED


def word_vanish(node, path):
    return word_value(node, path, lambda el: word_onoff(el.get(W + "val", "true")))


def word_ref(node, path):
    return word_value(node, path, lambda el: el.get(W + "val") or MALFORMED)


class WordVisibility:
    """Bounded Open XML style signals, not a model of the Word renderer."""

    def __init__(self, root):
        self.styles = {}
        self.defaults = {}
        self.resolved = {}
        self.start = False
        if root is None:
            return
        if root.tag != W + "styles":
            self.start = MALFORMED
            return
        self.start = word_vanish(root, f"{W}docDefaults/{W}rPrDefault/{W}rPr/{W}vanish")
        for el in root.findall(W + "style"):
            key, kind = el.get(W + "styleId"), el.get(W + "type")
            if not key:
                continue
            if key in self.styles:
                self.styles[key] = MALFORMED
            else:
                self.styles[key] = (kind, word_ref(el, W + "basedOn"),
                                    word_vanish(el, f"{W}rPr/{W}vanish"))
            if kind in ("paragraph", "character"):
                default = word_onoff(el.get(W + "default", "false"))
                if default is MALFORMED or (default is True and kind in self.defaults):
                    self.defaults[kind] = MALFORMED
                elif default is True:
                    self.defaults[kind] = key

    def toggles(self, kind, key):
        if key is None:
            key = self.defaults.get(kind)
        if key is None:
            return False
        lookup = (kind, key)
        if lookup in self.resolved:
            return self.resolved[lookup]
        current, seen, parity = key, set(), False
        while current is not None:
            if current in seen or len(seen) >= MAX_STYLE_CHAIN:
                parity = MALFORMED
                break
            seen.add(current)
            entry = self.styles.get(current, MALFORMED)
            if entry is MALFORMED or entry[0] != kind or MALFORMED in entry:
                parity = MALFORMED
                break
            _, current, flag = entry
            parity ^= flag is True
        self.resolved[lookup] = parity
        return parity

    def scan_story(self, root, hits):
        stack = [(root, None)]
        while stack:
            node, paragraph = stack.pop()
            if node.tag == W + "p":
                paragraph = word_ref(node, f"{W}pPr/{W}pStyle")
            if node.tag == W + "r" and any(
                (t.text or "").strip() for t in node if t.tag in (W + "t", W + "delText", W + "instrText")
            ):
                direct = word_vanish(node, f"{W}rPr/{W}vanish")
                if direct is True:
                    hits["word_direct_hidden_text_runs"] += 1
                elif direct is not False:
                    character = word_ref(node, f"{W}rPr/{W}rStyle")
                    values = (direct, self.start, self.toggles("paragraph", paragraph),
                              self.toggles("character", character))
                    if MALFORMED in values:
                        hits["word_unresolved_hidden_text_runs"] += 1
                    elif sum(value is True for value in values) % 2:
                        hits["word_style_hidden_text_runs"] += 1
            stack.extend((child, paragraph) for child in node)


def scan_office(path, ext):
    expected, kind = OFFICE_KIND[ext]
    office_type = f"application/vnd.openxmlformats-officedocument.{kind}.main+xml"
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
        if "docProps/app.xml" in names:
            app = read_xml(z, "docProps/app.xml", budget)
            for tag, category in (("Company", "office_company_fields"), ("Manager", "office_manager_fields")):
                hits[category] += sum(
                    bool((n.text or "").strip()) for n in app.findall(f"{{{EXTENDED}}}{tag}")
                )
        if "docProps/custom.xml" in names:
            custom = read_xml(z, "docProps/custom.xml", budget)
            hits["office_custom_property_entries"] += len(custom.findall(f"{{{CUSTOM}}}property"))
        if ext == ".docx":
            styles = read_xml(z, "word/styles.xml", budget) if "word/styles.xml" in names else None
            visibility = WordVisibility(styles)
            for name in sorted(names):
                if name == expected or re.fullmatch(r"word/(?:header|footer)\d+\.xml|word/(?:footnotes|endnotes|comments)\.xml", name):
                    root = read_xml(z, name, budget)
                    visibility.scan_story(root, hits)
                    hits["word_comments"] += sum(1 for _ in root.iter(f"{{{WORD}}}comment"))
                    for kind in ("ins", "del", "moveFrom", "moveTo", "pPrChange", "rPrChange",
                                 "tblPrChange", "trPrChange", "tcPrChange", "sectPrChange"):
                        hits["word_revision_markers"] += sum(1 for _ in root.iter(f"{{{WORD}}}{kind}"))
        elif ext == ".xlsx":
            workbook = read_xml(z, expected, budget)
            if workbook.tag != f"{{{SHEET}}}workbook":
                raise Unsupported("unsupported workbook XML")
            for x in workbook.iter(f"{{{SHEET}}}sheet"):
                state = x.attrib.get("state")
                if state in ("hidden", "veryHidden"):
                    hits["excel_hidden_sheets"] += 1
            for name in sorted(names):
                if re.fullmatch(r"xl/worksheets/[^/]+\.xml", name):
                    sheet = read_xml(z, name, budget)
                    if sheet.tag != f"{{{SHEET}}}worksheet":
                        raise Unsupported("unsupported worksheet XML")
                    for target, category in (
                        (f"{{{SHEET}}}sheetData/{{{SHEET}}}row", "excel_explicit_hidden_rows"),
                        (f"{{{SHEET}}}cols/{{{SHEET}}}col", "excel_explicit_hidden_column_ranges"),
                    ):
                        hits[category] += sum(
                            node.get("hidden") in ("1", "true") for node in sheet.findall(target)
                        )
                elif re.fullmatch(r"xl/comments(?:/comment|)(?:\d+)?\.xml", name):
                    hits["excel_comments"] += sum(1 for _ in read_xml(z, name, budget).iter(f"{{{SHEET}}}comment"))
                elif re.fullmatch(r"xl/threadedComments/threadedComment\d+\.xml", name):
                    root = read_xml(z, name, budget)
                    hits["excel_comments"] += sum(1 for node in root.iter() if node.tag in (
                        f"{{{THREAD}}}threadedComment", f"{{{THREAD}}}ThreadedComment"))
        else:
            if read_xml(z, expected, budget).tag != f"{{{PRESENT}}}presentation":
                raise Unsupported("unsupported presentation XML")
            for name in sorted(names):
                if re.fullmatch(r"ppt/slides/slide[0-9]+\.xml", name):
                    slide = read_xml(z, name, budget)
                    if slide.tag != f"{{{PRESENT}}}sld":
                        raise Unsupported("unsupported slide XML")
                    hits["powerpoint_hidden_slides"] += slide.get("show") in ("0", "false")
                elif re.fullmatch(r"ppt/notesSlides/notesSlide[0-9]+\.xml", name):
                    notes = read_xml(z, name, budget)
                    if notes.tag != f"{{{PRESENT}}}notes":
                        raise Unsupported("unsupported notes XML")
                    for shape in notes.iter(f"{{{PRESENT}}}sp"):
                        ph = shape.find(f"{{{PRESENT}}}nvSpPr/{{{PRESENT}}}nvPr/{{{PRESENT}}}ph")
                        body = shape.find(f"{{{PRESENT}}}txBody")
                        if ph is not None and ph.get("type") == "body" and body is not None:
                            hits["powerpoint_text_note_shapes"] += int(any(
                                (t.text or "").strip() for t in body.iter(f"{{{DRAW}}}t")
                            ))
                elif re.fullmatch(r"ppt/comments/[^/]+\.xml", name):
                    comments = read_xml(z, name, budget)
                    hits["powerpoint_comment_entries"] += sum(
                        n.tag in (f"{{{PRESENT}}}cm", f"{{{PPT_MODERN}}}cm", f"{{{PPT_MODERN}}}reply")
                        for n in comments.iter()
                    )
                elif name in ("ppt/commentAuthors.xml", "ppt/authors.xml"):
                    authors = read_xml(z, name, budget)
                    hits["powerpoint_comment_author_entries"] += sum(
                        n.tag in (f"{{{PRESENT}}}cmAuthor", f"{{{PPT_MODERN}}}author")
                        for n in authors.iter()
                    )
    return hits


def supports_pypdf(version):
    """Accept the supported stable 7.x line from the security floor onward."""
    match = re.fullmatch(r"7\.(\d+)\.(\d+)(?:\.post\d+)?", version)
    return bool(match and (int(match[1]), int(match[2])) >= (3, 1))


def scan_pdf(path):
    try:
        from pypdf import PdfReader, __version__
        if not supports_pypdf(__version__):
            raise Unsupported("PDF inspection needs pypdf >=7.3.1,<8")
    except ImportError:
        raise Unsupported("PDF inspection needs local pypdf >=7.3.1,<8") from None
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
                elif subtype in REVIEW_SUBTYPES:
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
        if ext not in (*OFFICE_KIND, ".pdf"):
            raise Unsupported("unsupported input format")
        if not path.is_file() or path.stat().st_size > MAX_FILE:
            raise Unsupported("input is missing or exceeds the file limit")
        with contextlib.redirect_stderr(io.StringIO()):
            hits = scan_pdf(path) if ext == ".pdf" else scan_office(path, ext)
    except Unsupported as err:
        print(json.dumps({"status": "not_scanned", "reason": str(err), "clearance": False, "scope_notice": SCOPE_NOTICE}))
        return 2
    except Exception:
        print(json.dumps({"status": "not_scanned", "reason": "malformed or unsupported file", "clearance": False, "scope_notice": SCOPE_NOTICE}))
        return 2
    findings = dict(sorted((k, count) for k, count in hits.items() if count))
    status = "review" if findings else "no_supported_signal_seen"
    print(json.dumps({"status": status, "findings": findings, "clearance": False, "scope_notice": SCOPE_NOTICE}))
    return int(bool(findings))


if __name__ == "__main__":
    raise SystemExit(main())
