"""Search the milestone ledger, category membership, and skill paths offline."""
import argparse
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
ENTRY=re.compile(r"^- ([a-z0-9]+(?:-[a-z0-9]+)*) — (.+)$")
TOKENS=re.compile(r"[a-z0-9]+")
VERSION=re.compile(r"^### (v\d+\.\d+(?:\.\d+)?) \| .+$")


def words(text):
    return set(TOKENS.findall(text.casefold()))


def catalog(root):
    text=(root/"docs"/"SKILL-HISTORY.md").read_text(encoding="utf-8")
    if "## Release ledger\n" not in text:
        raise ValueError("release ledger not found")
    groups=json.loads((root/"categories.json").read_text(encoding="utf-8"))
    categories={name:g["id"] for g in groups for name in g["skills"]}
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
                             "path":path.relative_to(root).as_posix(),
                             "category":categories.get(name)}
    return found


def search(items, query, limit):
    tokens=words(query)
    if not tokens:
        raise ValueError("supply a descriptive search query")
    phrase="-".join(TOKENS.findall(query.casefold()))
    hits=[]
    for name,row in items.items():
        exact=name==query.casefold().strip()
        contiguous=len(tokens)>1 and phrase in name
        score=6*len(tokens & words(name))+2*len(tokens & words(row["purpose"]))+20*exact+8*contiguous
        if score:
            hits.append((score,name,row))
    return [dict(row,score=score) for score,_,row in sorted(hits,key=lambda x:(-x[0],x[1]))[:limit]]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("query")
    p.add_argument("--limit",type=int,default=5)
    p.add_argument("--category", help="Category ID from categories.json")
    a=p.parse_args()
    try:
        if not 1<=a.limit<=20:
            raise ValueError("limit must be between 1 and 20")
        items=catalog(ROOT)
        if a.category:
            if not any(row["category"]==a.category for row in items.values()):
                raise ValueError(f"unknown category: {a.category}")
            items={name:row for name,row in items.items() if row["category"]==a.category}
        aliases_path=ROOT/"skill-redirects.json"
        redirects=json.loads(aliases_path.read_text(encoding="utf-8")) if aliases_path.is_file() else {}
        old_name=a.query.casefold().strip()
        if old_name in redirects:
            target=redirects[old_name]
            if target is None:
                print(json.dumps([{"retired":old_name,"replacement":None}]))
                return 1
            results=search(items,target,1)
            results=[dict(row,redirected_from=old_name) for row in results]
        else:
            results=search(items,a.query,a.limit)
    except (OSError,ValueError) as err:
        p.exit(2,f"Error: {err}\n")
    print(json.dumps(results,ensure_ascii=False,indent=2))
    return int(not results)


if __name__=="__main__":
    raise SystemExit(main())
