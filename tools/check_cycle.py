"""Validate the manifest and only the named, newly built skill directories."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = re.compile(r"\d+\.\d+\.\d+")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_skill(directory):
    folder = directory.resolve()
    require(folder.parent == ROOT / "skills", "skill must be directly under skills/")
    require(NAME.fullmatch(folder.name) and len(folder.name) <= 64, "invalid skill folder name")
    text = (folder / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.+)\Z", text, re.S)
    require(front is not None, f"{folder.name}: missing frontmatter or body")
    attrs = yaml.safe_load(front[1])
    require(isinstance(attrs, dict) and attrs.get("name") == folder.name, "name mismatch")
    description = attrs.get("description", "")
    require(isinstance(description, str) and description.startswith("Use when ") and len(description) <= 300, "invalid trigger")
    require(len(front[2].splitlines()) <= 70, "skill instructions are too long")
    examples = (folder / "examples.md").read_text(encoding="utf-8")
    require(2 <= len(re.findall(r"^## ", examples, re.M)) <= 3, "need two or three example headings")
    for checker in sorted((folder / "scripts").glob("test_*.py")):
        subprocess.run([sys.executable, str(checker)], cwd=folder, check=True, timeout=30)
    print(f"PASS {folder.name}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("skills", nargs="*", type=Path)
    args = cli.parse_args()
    try:
        manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        require(VERSION.fullmatch(version) and manifest["version"] == version, "version mismatch")
        require(manifest["name"] == "astra-skills-lab" and manifest["description"], "invalid plugin identity")
        require(not {"mcp", "hooks", "apps"} & manifest.keys(), "skills-only package")
        for skill in args.skills:
            check_skill(skill)
        print("PASS plugin manifest/version")
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError, subprocess.SubprocessError) as err:
        cli.exit(1, f"FAIL {err}\n")


if __name__ == "__main__":
    main()
