"""Check simple inline Markdown relative paths. No network access."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

INLINE=re.compile(r"!?\[[^\]\n]*\]\(([^()\s]+)\)")
FENCE=re.compile(r"^\s{0,3}(`{3,}|~{3,})")


def check(root, files):
    result={"checked":0,"skipped":0,"issues":[]}
    for name in files:
        path=(root/name).resolve()
        if not path.is_relative_to(root) or path.suffix.lower() not in (".md",".markdown"):
            raise ValueError("Markdown input must be inside root")
        if not path.is_file():
            raise ValueError("expected a regular Markdown input file")
        fence=None
        for i,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
            f=FENCE.match(line)
            if f:
                block=f[1]
                if fence is None: fence=block
                elif block[0]==fence[0] and len(block)>=len(fence): fence=None
                continue
            if fence:
                continue
            for m in INLINE.finditer(line):
                link=m[1]
                link=link[1:-1] if link.startswith("<") and link.endswith(">") else link
                u=urlsplit(link)
                if u.scheme or u.netloc or not u.path or u.path.startswith("/"):
                    result["skipped"]+=1
                    continue
                result["checked"]+=1
                decoded=unquote(u.path)
                if "\\" in decoded or "\x00" in decoded:
                    status="unsupported-path"
                else:
                    target=(path.parent/decoded).resolve()
                    status="escaping-root" if not target.is_relative_to(root) else (
                           "missing" if not target.exists() else None)
                if status:
                    result["issues"].append({"file":path.relative_to(root).as_posix(),
                                             "line":i,"status":status})
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",required=True,type=Path)
    p.add_argument("files",nargs="+",type=Path)
    a=p.parse_args()
    try:
        result=check(a.root.resolve(strict=True),a.files)
    except (OSError,ValueError,RuntimeError) as err:
        p.exit(2,f"Error: {err}\n")
    print(json.dumps(result,indent=2))
    return int(bool(result["issues"]))


if __name__=="__main__":
    raise SystemExit(main())
