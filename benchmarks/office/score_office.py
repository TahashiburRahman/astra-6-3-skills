"""Create synthetic fixtures and score native file properties; not a render test."""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

W="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
S="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
A="http://schemas.openxmlformats.org/drawingml/2006/main"
P="http://schemas.openxmlformats.org/presentationml/2006/main"
C="http://schemas.openxmlformats.org/drawingml/2006/chart"


def ns(t,name):return "{"+t+"}"+name


def xml(z,path):return ET.fromstring(z.read(path))


def joined(node):
    return " ".join(t for t in node.itertext() if t.strip())


def docx(path):
    def revision_view(node, accept):
        if (accept and node.tag==ns(W,"del")) or (not accept and node.tag==ns(W,"ins")):
            return ""
        if node.tag in (ns(W,"t"),ns(W,"delText")):
            return node.text or ""
        return "".join(revision_view(child, accept) for child in node)
    with ZipFile(path) as z:
        assert z.testzip() is None
        d=xml(z,"word/document.xml")
        ins=list(d.iter(ns(W,"ins"))); dels=list(d.iter(ns(W,"del")))
        return {"title_heading_retained":all(t in joined(d) for t in ("Operations memo","Decision record")),
                "table_and_owner_retained":(len(list(d.iter(ns(W,"tbl"))))==1 and
                    sum("Fictional Operations" in joined(x) for x in d.iter(ns(W,"p")))>=2 and "Pending" in joined(d)),
                "tracked_old_date":bool(dels) and "14 April 2027" in revision_view(d,False) and "21 April 2027" not in revision_view(d,False),
                "tracked_new_date":bool(ins) and "21 April 2027" in revision_view(d,True) and "14 April 2027" not in revision_view(d,True),
                "reviewer_on_both":bool(ins and dels) and all(e.get(ns(W,"author"))=="Fictional Reviewer" for e in ins+dels)}


def xlsx(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        book=xml(z,"xl/workbook.xml")
        names=[e.get("name") for e in book.iter(ns(S,"sheet"))]
        sheet=xml(z,"xl/worksheets/sheet2.xml")
        cells={e.get("r"):e for e in sheet.iter(ns(S,"c"))}
        def val(cell,key):
            n=cells.get(cell)
            if n is None:return ""
            t=n.find(ns(S,key));return t.text or "" if t is not None else ""
        def normalized(value):return re.sub(r"[\s$']", "", value).upper()
        formulas=[normalized(val(f"B{i}","f"))==f"INPUTS!C{i}-INPUTS!B{i}" for i in (2,3,4)]
        teams=[normalized(val(f"A{i}","f"))==f"INPUTS!A{i}" for i in (2,3,4)]
        total=normalized(val("B5","f")) in ("SUM(B2:B4)","B2+B3+B4")
        cache_strings=[val(f"B{i}","v") for i in (2,3,4,5)]
        caches=[float(v) if v else None for v in cache_strings]
        teamcache=[val(f"A{i}","v") for i in (2,3,4)]
        charts=[root for n in z.namelist() if n.startswith("xl/") and "/charts/" in n and n.endswith(".xml")
                if (root:=xml(z,n)).tag==ns(C,"chartSpace")]
        def good_chart(e):
            bars=list(e.iter(ns(C,"barDir")))
            refs={normalized(f.text or "") for f in e.iter(ns(C,"f"))}
            return any(x.get("val")=="col" for x in bars) and {"SUMMARY!A2:A4","SUMMARY!B2:B4"}<=refs
        return {"two_named_sheets":names==["Inputs","Summary"],"links_and_delta_formulas":all(formulas+teams),
                "total_formula":total,"valid_caches":caches==[-2,2,-1,-1] and teamcache==["Ash","Pine","Moss"],
                "editable_chart_from_rows":any(map(good_chart,charts))}


def pptx(path):
    titles=["Beacon relay","Delivery loop","Evidence and limits"]
    notes=["Introduce the fictional project.","Point out the return route.","State that this is a demo."]
    with ZipFile(path) as z:
        assert z.testzip() is None
        deck=xml(z,"ppt/presentation.xml");dims=deck.find(ns(P,"sldSz"))
        s=[xml(z,f"ppt/slides/slide{i}.xml") for i in (1,2,3)]
        def content(el):return [e.text for e in el.iter(ns(A,"t")) if e.text]
        n=[xml(z,f"ppt/notesSlides/notesSlide{i}.xml") for i in (1,2,3)]
        def placeholder(slide,title):
            return any(title in content(shape) and any(x.get("type") in ("title","ctrTitle")
                       for x in shape.iter(ns(P,"ph"))) for shape in slide.iter(ns(P,"sp")))
        return {"three_wide_slides":len(list(deck.iter(ns(P,"sldId"))))==3 and
                    abs(int(dims.attrib["cx"])/int(dims.attrib["cy"])-16/9)<.01,
                "exact_titles":all(title in content(j) for title,j in zip(titles,s)),
                "real_title_placeholders":all(placeholder(j,title) for j,title in zip(s,titles)),
                "body_text_distinct":all(any(t!=title and len(t)>6 for t in content(j)) for title,j in zip(titles,s)),
                "exact_slide_notes":all(note in content(j) for note,j in zip(notes,n))}


def pdf(path):
    from pypdf import PdfReader
    from pypdf.generic import ContentStream
    reader=PdfReader(path)
    texts=[p.extract_text() or "" for p in reader.pages]
    fields=reader.get_fields() or {}
    field=fields.get("Reference",{})
    second=list(reader.pages[1].get("/Annots",[])) if len(reader.pages)>1 else []
    appearance=False
    widget=False
    for ref in second:
        a=ref.get_object()
        if a.get("/Subtype")!="/Widget":continue
        owner=a.get("/Parent",a);owner=owner.get_object()
        if a.get("/T", owner.get("/T"))!="Reference":continue
        widget=True
        forms=a.get("/AP",{})
        ap=forms.get("/N")
        if ap:
            try:
                operations=ContentStream(ap.get_object(),reader).operations
                for operands, operator in operations:
                    if operator in (b"Tj",b"TJ") and "FICTIONAL-42" in str(operands):
                        appearance=True
            except (AttributeError,TypeError,ValueError):
                pass
    return {"two_pages":len(texts)==2,"page_order":len(texts)==2 and "APPROVED SUMMARY" in texts[0] and "INTAKE FORM" in texts[1],
            "excluded_index":not any("DRAFT INDEX" in t for t in texts),"editable_filled_field":widget and field.get("/V")=="FICTIONAL-42" and field.get("/FT")=="/Tx",
            "stored_visible_appearance":appearance}


JOBS={"office-docx-builder":("reviewed.docx",docx),"office-xlsx-builder":("capacity.xlsx",xlsx),
      "office-pptx-builder":("relay.pptx",pptx),"office-pdf-toolkit":("intake.pdf",pdf)}


def score(output):
    result={}
    for skill,(filename,check) in JOBS.items():
        try:
            checks={k:bool(v) for k,v in check(output/filename).items()}
            result[skill]={"score":100*sum(checks.values())//len(checks),"checks":checks}
        except Exception as e:
            result[skill]={"score":0,"read_error":str(e).replace(str(output)+"/","")}
    return result


def fixtures(folder):
    from docx import Document
    from reportlab.pdfgen import canvas
    folder.mkdir(parents=True,exist_ok=True)
    doc=Document()
    doc.add_heading("Operations memo",0);doc.add_heading("Decision record",1)
    doc.add_paragraph("Effective date: 14 April 2027.");doc.add_paragraph("Owner: Fictional Operations.")
    for row,values in zip(doc.add_table(rows=2,cols=2).rows,[("Status","Owner"),("Pending","Fictional Operations")]):
        for cell,val in zip(row.cells,values):cell.text=val
    doc.save(folder/"original.docx")
    c=canvas.Canvas(str(folder/"binder.pdf"))
    c.drawString(72,720,"DRAFT INDEX: do not include");c.showPage()
    c.drawString(72,720,"INTAKE FORM")
    c.acroForm.textfield(name="Reference",tooltip="Reference",x=72,y=625,width=210,height=28)
    c.showPage();c.drawString(72,720,"APPROVED SUMMARY");c.showPage();c.save()


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("prepare","score"))
    p.add_argument("folder",type=Path)
    args=p.parse_args()
    if args.mode=="prepare":fixtures(args.folder)
    else:print(json.dumps(score(args.folder),indent=2))
