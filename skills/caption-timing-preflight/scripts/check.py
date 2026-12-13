"""Read-only SubRip timing and approximate density checks."""
import argparse
import json
from pathlib import Path
import re

TIME = r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})"
TIMING = re.compile(TIME+r"[ \t]+-->[ \t]+"+TIME)
TAG = re.compile(r"</?(?:b|i|u)>", re.I)


def ms(fields):
    h, m, s, frac = map(int, fields)
    return ((h*60 + m)*60 + s)*1000 + frac


def check(source, max_cps, max_line):
    blocks = re.split(r"\n[ \t]*\n+", source.strip()) if source.strip() else []
    if not blocks:
        raise ValueError("no cues")
    previous_end, previous_start = None, None
    seen, issues = set(), []
    for pos, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if len(lines) < 3 or not re.fullmatch(r"[0-9]+", lines[0].strip()):
            raise ValueError(f"cue position {pos}: invalid identifier or missing text")
        cue = int(lines[0])
        match = TIMING.fullmatch(lines[1].strip())
        if not match:
            raise ValueError(f"cue position {pos}: unsupported or malformed time line")
        start, stop = ms(match.groups()[:4]), ms(match.groups()[4:])
        widths = [len(TAG.sub("", line).strip()) for line in lines[2:]]
        flags = []
        if cue in seen:
            flags.append("duplicate-id")
        seen.add(cue)
        if not any(widths):
            flags.append("empty-text")
        if stop <= start:
            flags.append("nonpositive-duration")
        if previous_start is not None and start < previous_start:
            flags.append("nonmonotonic-start")
        if previous_end is not None and start < previous_end:
            flags.append("overlap-or-unsorted")
        if stop > start:
            previous_end = max(stop, previous_end if previous_end is not None else stop)
        previous_start = start
        chars = sum(widths) + max(0, len(widths)-1)
        if max_cps is not None and stop > start and chars*1000 > max_cps*(stop-start):
            flags.append("dense-cue")
        if max_line is not None and max(widths) > max_line:
            flags.append("long-line")
        if flags:
            issues.append({"position":pos,"id":cue,"start_ms":start,"end_ms":stop,"flags":flags})
    return {"cues":len(blocks),"issues":issues,"limits":{"max_cps":max_cps,"max_line":max_line}}


def positive(value):
    n = int(value)
    if n <= 0:
        raise argparse.ArgumentTypeError("threshold must be positive")
    return n


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("--max-cps",type=positive)
    p.add_argument("--max-line",type=positive)
    a = p.parse_args()
    try:
        if not a.file.is_file():
            raise ValueError("expected a regular input file")
        report = check(a.file.read_text(encoding="utf-8-sig"),a.max_cps,a.max_line)
    except (OSError,ValueError) as err:
        p.exit(2,f"Error: {err}\n")
    print(json.dumps(report,indent=2))
    return int(bool(report["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
