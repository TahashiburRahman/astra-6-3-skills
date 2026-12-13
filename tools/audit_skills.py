"""Report observable skill features; overlap and example signals are not quality grades."""
import argparse
import csv
import json
from pathlib import Path
import re
from statistics import median

ROOT=Path(__file__).resolve().parents[1]
STOP=set("a an and are as at be before by for from in into is it its of on or that the their then to use using when where which with without you your".split())
CHECK=re.compile(r"\b(?:assert|count|equals?|flag|label|name|only|retain|show|verify|reject|report|cite|must|preserve|separate|exclude|compare)\b|\d",re.I)


def words(x):
    return {t for t in re.findall(r"[a-z0-9]{3,}",x.lower()) if t not in STOP}


def scan(root):
    rows={}
    terms={}
    for p in sorted((root/"skills").glob("*/SKILL.md")):
        name=p.parent.name
        text=p.read_text(encoding="utf-8")
        _, meta, body = text.split("---",2)
        exp=p.with_name("examples.md")
        e=re.findall(r"^Expected:\s*(.*?)(?=^## |\Z)", exp.read_text(encoding="utf-8"),re.S|re.M) if exp.is_file() else []
        terms[name]=words(meta.split("description:",1)[-1])
        rows[name]={"skill":name,"bytes":p.stat().st_size,"numbered_steps":len(re.findall(r"^\s*\d+[.)] ",body,re.M)),
                    **{d:sum(f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc" for f in p.with_name(d).rglob("*")) for d in ("references","scripts","assets")},
                    "examples":len(e),"examples_with_check_signal":sum(bool(CHECK.search(t)) for t in e)}
    for name in rows:
        scores=sorted(((len(t & terms[name])/max(1,len(t|terms[name])),n) for n,t in terms.items() if n!=name),
                      key=lambda x:(-x[0],x[1]))
        rows[name].update(nearest_description=scores[0][1] if scores else "",overlap=round(scores[0][0],3) if scores else 0)
    return list(rows.values())


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--csv",type=Path,help="Optional path for per-skill evidence")
    a=cli.parse_args()
    result=scan(ROOT)
    if a.csv:
        with a.csv.open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=result[0],lineterminator="\n")
            w.writeheader()
            w.writerows(result)
    print(json.dumps({"skills":len(result),"median_bytes":median(r["bytes"] for r in result),
                      "under_500_bytes":sum(r["bytes"]<500 for r in result),
                      "with_reference":sum(r["references"]>0 for r in result),
                      "with_script":sum(r["scripts"]>0 for r in result),
                      "with_asset":sum(r["assets"]>0 for r in result)}))


if __name__=="__main__":
    main()
