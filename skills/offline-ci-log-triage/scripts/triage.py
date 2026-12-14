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
    r"npm error (?:code ELIFECYCLE|command failed)|"
    r"make(?:\[\d+\])?: \*\*\* .+ Error [1-9]\d*|"
    r"FAIL(?:\s+\S+\s+(?:\[build failed\]|\[setup failed\]|\d+(?:\.\d+)?s(?:\s+\[.*\])?))?|"
    r"BUILD (?:FAILED|FAILURE)(?:\s+in\s+[^\r\n]+)?|"
    r"(?:\[ERROR\]\s+)?Failed to execute goal\s+[^\r\n]+|"
    r"(?:Execution failed for task\s+[^\r\n]+|error: test failed, to rerun pass\s+[^\r\n]+))$", re.I
)
WARN = re.compile(r"^(?:(?:npm\s+)?WARN(?:ING)?\b|##\[warning\]|::warning::)", re.I)
RULES = (
    (100, "typescript", re.compile(
        r"^[^:()\s][^:()]*\((?P<src>[1-9]\d{0,6}),(?P<col>[1-9]\d{0,6})\): error TS\d{4,6}\b")),
    (100, "c-cpp", re.compile(
        r"^[^:\s][^:]*:(?P<src>[1-9]\d{0,6}):(?P<col>[1-9]\d{0,6}): (?:fatal )?error:")),
    (100, "javac", re.compile(
        r"^(?:\[ERROR\]\s+)?[^\s][^\r\n]*\.java:"
        r"(?:\[(?P<src>[1-9]\d{0,6}),(?P<col>[1-9]\d{0,6})\]\s+|"
        r"(?P<java_src>[1-9]\d{0,6}):\s+error:\s*)"
        r"(?=\S)")),
    (100, "go-compiler", re.compile(
        r"^[^\s][^\r\n]*\.go:(?P<src>[1-9]\d{0,6}):(?P<col>[1-9]\d{0,6}):\s+"
        r"(?:undefined:|syntax error:|unexpected\b|cannot\b|invalid\b|"
        r"missing\b|not enough arguments\b|too many arguments\b|"
        r"no new variables\b|import cycle\b|[^\r\n]{1,512}(?:declared and not used|imported and not used)\b)")),
    (100, "rust", re.compile(r"^error\[E\d{4}\]:\s")),
    (96, "dependency-lock", re.compile(
        r"^(?:(?:npm error|npm ERR!) .*?(?:package-lock\.json|npm-shrinkwrap\.json).*?in sync\b|ERR_PNPM_OUTDATED_LOCKFILE\b)")),
    (92, "missing-python-dependency", re.compile(r"^ModuleNotFoundError: No module named\s")),
    (89, "pytest-failure", re.compile(r"^FAILED [\w./-]+\.py::[\w\-\[\]:]+(?:\s+-\s+|\s*$)")),
    (88, "go-test", re.compile(r"^--- FAIL: [\w./-]+ \(\d+(?:\.\d+)?s\)$")),
    (88, "gradle-test", re.compile(
        r"^[\w.$]+\s+>\s+[^\r\n]{1,512}\s+FAILED$")),
    (87, "cargo-test", re.compile(r"^test [\w:.$-]+ \.\.\. FAILED$")),
    (86, "jest-or-vitest", re.compile(
        r"^FAIL\s+(?:\S+\s+)?[^\r\n]+\.(?:test|spec)\.[cm]?[jt]sx?"
        r"(?:\s+\([^\r\n]{1,80}\)|\s+>\s+[^\r\n]{1,512})?$")),
    (85, "maven-test", re.compile(
        r"^(?:\[(?:ERROR|INFO)\]\s+)?Tests run: \d+, "
        r"Failures: (?:[1-9]\d*|0(?=, Errors: [1-9]\d*)), Errors: \d+,"
        r" Skipped: \d+[^\r\n]*<<< (?:FAILURE|ERROR)!")),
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
        line = GROUP.sub("", line)
        if WARN.match(line):
            continue
        if WRAPPER.fullmatch(line):
            wrappers += 1
            continue
        for rank, family, rule in RULES:
            match = rule.match(line)
            if match and (best is None or rank > best[0]):
                result = {"family": family, "log_line": number}
                for group, key in (("src", "source_line"), ("java_src", "source_line"),
                                   ("col", "source_column")):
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
