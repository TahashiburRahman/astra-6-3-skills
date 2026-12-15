"""Generate reproducible, installable skills-only ZIPs from an explicit subset."""
import argparse
import json
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
ALLOWED = {".md", ".py", ".json", ".yaml", ".yml", ".txt", ".csv", ".srt", ".svg"}


def clean_string(value, regex):
    if not isinstance(value,str) or not regex.fullmatch(value) or len(value)>64:
        raise ValueError("invalid package, skill, or version name")
    return value


def package_entries(root, pack, spec):
    clean_string(pack, NAME)
    version = clean_string((root/"VERSION").read_text(encoding="utf-8").strip(), re.compile(r"\d+\.\d+\.\d+"))
    if not isinstance(spec,dict) or set(spec)!={"description","skills"}:
        raise ValueError("invalid pack specification")
    selected, desc = spec["skills"], spec["description"]
    if not isinstance(desc,str) or not desc.strip() or not isinstance(selected,list) or not selected:
        raise ValueError("pack requires description and at least one skill")
    names = [clean_string(s,NAME) for s in selected]
    if len(set(names)) != len(names):
        raise ValueError("duplicate skill")
    license_file=root/"LICENSE"
    if license_file.is_symlink() or not license_file.is_file() or not license_file.stat().st_size:
        raise ValueError("missing regular LICENSE")
    source_manifest = json.loads((root/"plugin.json").read_text(encoding="utf-8"))
    author = source_manifest["author"]["name"]
    if not isinstance(author, str) or not author.strip():
        raise ValueError("missing plugin author")
    interface = dict(source_manifest["extensions"]["com.openai"]["interface"])
    if interface.get("developerName") != author:
        raise ValueError("plugin author and developer name do not match")
    credit = f"Original developer: {author}."
    description = f"{credit} {desc}"
    if pack != source_manifest["name"]:
        interface["displayName"] = pack.replace("-", " ").title()
        interface["shortDescription"] = f"{credit} {len(names)} workflows."
    interface["longDescription"] = description
    manifest={"$schema":SCHEMA,"name":pack,"version":version,"description":description,
              "author":{"name":author},"extensions":{"com.openai":{"interface":interface}}}
    entries={"plugin.json":(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n").encode(),
             "LICENSE":license_file.read_bytes()}
    source=root/"skills"
    if source.is_symlink():
        raise ValueError("skills directory cannot be a symlink")
    for name in names:
        skill=source/name
        if skill.is_symlink() or not (skill/"SKILL.md").is_file():
            raise ValueError(f"missing regular skill: {name}")
        for member in sorted(skill.rglob("*")):
            relative=member.relative_to(skill)
            if any(p.startswith(".") or p=="__pycache__" for p in relative.parts):
                continue
            if member.is_symlink():
                raise ValueError(f"symlink in skill: {name}")
            if member.is_file() and (member.suffix.lower() in ALLOWED or (member.suffix.lower() == ".html" and relative.parts[0] == "assets")):
                entries[member.relative_to(root).as_posix()]=member.read_bytes()
        if f"skills/{name}/SKILL.md" not in entries:
            raise ValueError(f"missing entrypoint: {name}")
    return entries


def write_pack(output, entries):
    with ZipFile(output,"x") as archive:
        for path, data in sorted(entries.items()):
            record=ZipInfo(path,date_time=(1980,1,1,0,0,0))
            record.compress_type=ZIP_DEFLATED
            record.create_system=3
            record.external_attr=0o100644 << 16
            archive.writestr(record,data,compresslevel=9)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("names",nargs="*")
    a=p.parse_args()
    try:
        specs=json.loads((ROOT/"packs.json").read_text(encoding="utf-8"))
        chosen=a.names or sorted(specs)
        if len(set(chosen))!=len(chosen):
            raise ValueError("duplicate pack")
        pending=[(a.out/f"{name}.zip",package_entries(ROOT,name,specs[name])) for name in chosen]
        if any(path.exists() or path.is_symlink() for path,_ in pending):
            raise ValueError("output archive exists; choose a fresh output directory")
        a.out.mkdir(parents=True,exist_ok=True)
        for path,entries in pending:
            write_pack(path,entries)
            print(f"PASS {path.name}: {len(entries)} entries")
    except (ValueError,KeyError,OSError) as exc:
        p.exit(2,f"Error: {exc}\n")


if __name__=="__main__":
    main()
