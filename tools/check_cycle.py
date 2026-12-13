"""Validate the plugin manifest and requested skill directories."""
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
CHECK_ERRORS = (OSError, ValueError, KeyError, TypeError, yaml.YAMLError, subprocess.SubprocessError)
REQUEST_ERRORS = (OSError, RuntimeError, ValueError)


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
        label = checker.relative_to(folder)
        try:
            result = subprocess.run(
                [sys.executable, str(checker)], cwd=folder, timeout=30,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            )
        except subprocess.TimeoutExpired as err:
            raise ValueError(f"{label} timed out after {err.timeout} seconds") from err
        if result.returncode:
            output = result.stdout.decode("utf-8", errors="replace").strip()
            detail = f"\n{output}" if output else ""
            raise ValueError(f"{label} exited with status {result.returncode}{detail}")


def check_manifest():
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    require(VERSION.fullmatch(version) and manifest["version"] == version, "version mismatch")
    require(manifest["name"] == "astra-skills-lab" and manifest["description"], "invalid plugin identity")
    require(not {"mcp", "hooks", "apps"} & manifest.keys(), "skills-only package")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("skills", nargs="*", type=Path, metavar="DIRECTORY",
                     help="the skills/ root or one or more skill directories; omit for manifest only")
    args = cli.parse_args()
    skills_root = ROOT / "skills"
    requested = {}
    request_failed = False
    for path in args.skills:
        try:
            folder = path.resolve()
            if folder == skills_root:
                children = sorted(child for child in folder.iterdir() if child.is_dir())
                require(children, "no skill directories found")
                for child in children:
                    # Resolve each candidate independently, so a broken path cannot hide
                    # the remaining directories in a whole-library check.
                    try:
                        requested.setdefault(child.resolve(), child)
                    except (OSError, RuntimeError) as err:
                        request_failed = True
                        print(f"FAIL request {child}: {err}")
            else:
                requested.setdefault(folder, path)
        except REQUEST_ERRORS as err:
            request_failed = True
            print(f"FAIL request {path}: {err}")

    manifest_passed = False
    try:
        check_manifest()
    except CHECK_ERRORS as err:
        print(f"FAIL plugin manifest/version: {err}")
    else:
        manifest_passed = True
        print("PASS plugin manifest/version")

    failed = 0
    for folder, path in requested.items():
        label = folder.name if folder.parent == skills_root else str(path)
        try:
            check_skill(folder)
        except CHECK_ERRORS as err:
            failed += 1
            print(f"FAIL {label}: {err}")
        else:
            print(f"PASS {label}")

    count = len(requested)
    manifest_status = "passed" if manifest_passed else "failed"
    print(f"Skills: {count} checked, {count - failed} passed, {failed} failed; manifest: {manifest_status}.")
    return int(request_failed or not manifest_passed or failed > 0)


if __name__ == "__main__":
    sys.exit(main())
