"""Search only the milestone ledger and skill-path metadata; no API calls."""
import argparse
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
ENTRY=re.compile(r"^- ([a-z0-9]+(?:-[a-z0-9]+)*) — (.+)$")
TOKENS=re.compile(r"[a-z0-9]+")
VERSION=re.compile(r"^### (v\d+\.\d+) \| Cycle complete$")


def words(text):
    return set(TOKENS.findall(text.casefold()))


def catalog(root):
    text=(root/"AGENT_STATE.md").read_text(encoding="utf-8")
    if "## Release ledger\n" not in text:
        raise ValueError("release ledger not found")
    found={}
    version=None
    for line in text.split("## Release ledger\n",1)[1].splitlines():
        marker=VERSION.match(line)
        if marker:
            version=marker[1]
        item=ENTRY.match(line)
        if item and version:
            name,purpose=item.groups()
            path=root/"skills"/name/"SKILL.md"
            if path.is_file() and not path.is_symlink():
                found[name]={"name":name,"version":version,"purpose":purpose,
                             "path":path.relative_to(root).as_posix()}
    return found


def search(items, query, limit):
    tokens=words(query)
    if not tokens:
        raise ValueError("supply a descriptive search query")
    hits=[]
    for name,row in items.items():
        exact=name==query.casefold().strip()
        score=6*len(tokens & words(name))+2*len(tokens & words(row["purpose"]))+20*exact
        if score:
            hits.append((score,name,row))
    return [dict(row,score=score) for score,_,row in sorted(hits,key=lambda x:(-x[0],x[1]))[:limit]]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("query")
    p.add_argument("--limit",type=int,default=5)
    a=p.parse_args()
    try:
        if not 1<=a.limit<=20:
            raise ValueError("limit must be between 1 and 20")
        results=search(catalog(ROOT),a.query,a.limit)
    except (OSError,ValueError) as err:
        p.exit(2,f"Error: {err}\n")
    print(json.dumps(results,ensure_ascii=False,indent=2))
    return int(not results)


if __name__=="__main__":
    raise SystemExit(main())
