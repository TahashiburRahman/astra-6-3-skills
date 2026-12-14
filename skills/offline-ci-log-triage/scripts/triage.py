#!/usr/bin/env python3
"""Summarize a saved build log without reproducing any raw log text."""
import argparse
import json
from pathlib import Path
import re
import stat

MAX_BYTES = 4 * 1024 * 1024
MAX_LINE = 16384
ANSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")
STAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?Z[ \t]+")
GROUP = re.compile(r"^(?:##\[error\]|::error::)\s*")
WRAPPER = re.compile(
    r"^(?:(?:Error:\s*)?Process completed with exit code\s+[1-9]\d*\.?|"
    r"npm ERR! (?:code ELIFECYCLE|command failed)|"
    r"make(?:\[\d+\])?: \*\*\* .+ Error [1-9]\d*)$", re.I
)
WARN = re.compile(r"^(?:(?:npm\s+)?WARN(?:ING)?\b|##\[warning\]|::warning::)", re.I)
RULES = (
    (100, "typescript", re.compile(
        r"^[^:()\s][^:()]*\((?P<src>[1-9]\d{0,6}),(?P<col>[1-9]\d{0,6})\): error TS\d{4,6}\b")),
    (100, "c-cpp", re.compile(
        r"^[^:\s][^:]*:(?P<src>[1-9]\d{0,6}):(?P<col>[1-9]\d{0,6}): (?:fatal )?error:")),
    (100, "rust", re.compile(r"^error\[E\d{4}\]:\s")),
    (96, "dependency-lock", re.compile(
        r"^(?:(?:npm error|npm ERR!) .*?(?:package-lock\.json|npm-shrinkwrap\.json).*?in sync\b|ERR_PNPM_OUTDATED_LOCKFILE\b)")),
    (92, "missing-python-dependency", re.compile(r"^ModuleNotFoundError: No module named\s")),
    (89, "pytest-failure", re.compile(r"^FAILED [\w./-]+\.py::[\w\-\[\]:]+(?:\s+-\s+|\s*$)")),
)


def read_log(path):
    if path.is_symlink() or not stat.S_ISREG(path.stat().st_mode):
        raise ValueError("not a supported regular file")
    with path.open("rb") as file:
        raw = file.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("log exceeds the size limit")
    if b"\x00" in raw:
        raise ValueError("log is not supported text")
    return raw.decode("utf-8-sig")


def triage(text):
    best = None
    wrappers = long_lines = 0
    for number, raw in enumerate(text.split("\n"), start=1):
        if len(raw) > MAX_LINE:
            long_lines += 1
            continue
        line = STAMP.sub("", ANSI.sub("", raw).strip())
        if WARN.match(line):
            continue
        line = GROUP.sub("", line)
        if WRAPPER.fullmatch(line):
            wrappers += 1
            continue
        for rank, family, rule in RULES:
            match = rule.match(line)
            if match and (best is None or rank > best[0]):
                result = {"family": family, "log_line": number}
                for group, key in (("src", "source_line"), ("col", "source_column")):
                    if match.groupdict().get(group):
                        result[key] = int(match[group])
                best = rank, result
    return {"status": "candidate" if best else "unknown",
            "candidate": best[1] if best else None,
            "wrapper_failures": wrappers, "overlong_lines_skipped": long_lines}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    try:
        result = triage(read_log(args.log))
    except (OSError, ValueError, UnicodeError):
        # Do not echo input paths, file bytes, or parser exception details.
        print(json.dumps({"status": "unsupported", "candidate": None}))
        return 2
    print(json.dumps(result))
    return 0 if result["status"] == "candidate" else 1


if __name__ == "__main__":
    raise SystemExit(main())
