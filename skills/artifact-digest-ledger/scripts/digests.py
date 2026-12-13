"""Read only explicitly approved paths and emit SHA-256 with byte counts."""
import argparse
import hashlib
import json
from pathlib import Path


def digest(root, files):
    results=[]
    seen=set()
    for rel in files:
        if rel.is_absolute() or not rel.parts or any(p.startswith(".") for p in rel.parts):
            raise ValueError("paths must be explicit non-hidden relative files")
        if rel in seen:
            raise ValueError("duplicate path")
        seen.add(rel)
        target=root
        for part in rel.parts:
            target=target/part
            if target.is_symlink():
                raise ValueError("symlinked paths are not allowed")
        if not target.is_file():
            raise ValueError("expected a regular file")
        count=0
        h=hashlib.sha256()
        with target.open("rb") as stream:
            for data in iter(lambda:stream.read(2**20),b""):
                count+=len(data)
                h.update(data)
        results.append({"file":rel.as_posix(),"bytes":count,"sha256":h.hexdigest()})
    return sorted(results,key=lambda item:item["file"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,required=True)
    p.add_argument("files",type=Path,nargs="+")
    a=p.parse_args()
    try:
        result=digest(a.root.resolve(strict=True),a.files)
    except (OSError,ValueError,RuntimeError) as err:
        p.exit(2,f"Error: {err}\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    main()
