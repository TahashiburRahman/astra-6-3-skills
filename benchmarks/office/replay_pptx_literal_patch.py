"""Compare exact scoped editing and a library round trip on a generated PPTX."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import pptx
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches

ROOT = Path(__file__).resolve().parents[2]
CLI = ROOT / "skills/pptx-literal-text-patch/scripts/patch.py"
SLIDE = "ppt/slides/slide2.xml"
OLD, NEW = "Deadline: 1 June", "Deadline: 8 June"


def fixture(p):
    prs = pptx.Presentation()
    for label in ("Status: pending", OLD):
        s = prs.slides.add_slide(prs.slide_layouts[6])
        t = s.shapes.add_textbox(Inches(1), Inches(1), Inches(4), Inches(1))
        run = t.text_frame.paragraphs[0].add_run()
        run.text, run.font.bold = label, True
        s.notes_slide.notes_text_frame.text = "Keep reviewer notes"
    data = CategoryChartData()
    data.categories = ["Plan", "Actual"]
    data.add_series("Units", (3, 5))
    s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(1), Inches(2), Inches(5), Inches(3), data)
    prs.save(p / "canonical.pptx")
    # Valid alternate XML spelling: the same attribute with single quotes.
    # The chart, notes and embedded workbook come from python-pptx, not hand-built XML.
    with ZipFile(p / "canonical.pptx") as src, ZipFile(p / "source.pptx", "w", ZIP_DEFLATED) as dst:
        for name in src.namelist():
            payload = src.read(name)
            if name == SLIDE:
                assert payload.count(b'id="2"') == 1
                payload = payload.replace(b'id="2"', b"id='2'")
            dst.writestr(name, payload)
    return p / "source.pptx"


def report(input, output):
    presentation = pptx.Presentation(output)
    run = presentation.slides[1].shapes[0].text_frame.paragraphs[0].runs[0]
    with ZipFile(input) as src, ZipFile(output) as dst:
        unchanged = [n for n in src.namelist() if n != SLIDE]
        return {
            "new_value": run.text == NEW,
            "target_run_bold": run.font.bold is True,
            "other_members_retained": sum(n in dst.namelist() and src.read(n) == dst.read(n) for n in unchanged),
            "other_members_total": len(unchanged),
            "selected_slide_diff_is_only_literal": dst.read(SLIDE) == src.read(SLIDE).replace(OLD.encode(), NEW.encode()),
        }


def main():
    with TemporaryDirectory() as work:
        p = Path(work)
        src = fixture(p)
        astra, baseline, rejected = (p / n for n in ("astra.pptx", "baseline.pptx", "rejected.pptx"))
        options = ["--slide", "2", "--shape-id", "2", "--replace", NEW]
        subprocess.run([sys.executable, str(CLI), "patch", src, astra, *options, "--expect", OLD],
                       check=True, capture_output=True)

        deck = pptx.Presentation(src)
        run = deck.slides[1].shapes[0].text_frame.paragraphs[0].runs[0]
        assert run.text == OLD  # Same stale-value guard as the Astra edit.
        run.text = NEW
        deck.save(baseline)
        stale = subprocess.run([sys.executable, str(CLI), "patch", src, rejected, *options, "--expect", "stale"],
                               capture_output=True)
        result = {"python_pptx_version": pptx.__version__, "astra": report(src, astra),
                  "python_pptx_run_edit": report(src, baseline),
                  "stale_refused_no_output": stale.returncode != 0 and not rejected.exists()}
        assert result["astra"]["selected_slide_diff_is_only_literal"]
        assert result["astra"]["other_members_retained"] == result["astra"]["other_members_total"]
        assert result["astra"]["new_value"] and result["python_pptx_run_edit"]["new_value"]
        assert result["stale_refused_no_output"]
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
