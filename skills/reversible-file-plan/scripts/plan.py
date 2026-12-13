"""Dry-run ordered renames over a caller-supplied flat-folder inventory."""
import argparse
import json
from pathlib import Path
import re
import unicodedata

RESERVED = re.compile(r"(?:CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:\..*)?\Z", re.I)


def portable(name):
    if (not isinstance(name, str) or not name or name.endswith((" ", "."))
            or any(0xD800 <= ord(c) <= 0xDFFF for c in name)
            or any(ord(c) < 32 or c in '/\\<>:"|?*' for c in name)
            or RESERVED.fullmatch(name)):
        raise ValueError("entry names must be portable single path components")
    return unicodedata.normalize("NFC", name).casefold()


def plan(data):
    if not isinstance(data, dict) or set(data) != {"inventory", "moves"}:
        raise ValueError("expected inventory and moves")
    inventory, moves = data["inventory"], data["moves"]
    if not isinstance(inventory, list) or not isinstance(moves, list):
        raise ValueError("inventory and moves must be lists")
    occupied = {}
    for name in inventory:
        k = portable(name)
        if k in occupied:
            raise ValueError("ambiguous inventory after case and Unicode normalization")
        occupied[k] = name
    pending, targets = {}, set()
    for item in moves:
        if not isinstance(item, list) or len(item) != 2:
            raise ValueError("each move must be [from,to]")
        source, dest = item
        a, b = portable(source), portable(dest)
        if a not in occupied or occupied[a] != source:
            raise ValueError("source is missing or does not match inventory spelling")
        if a in pending or b in targets:
            raise ValueError("repeated source or destination")
        if a == b:
            raise ValueError("same-name, Unicode-only, and case-only moves need separate handling")
        pending[a] = (source, dest, b)
        targets.add(b)
    for target in targets:
        if target in occupied and target not in pending:
            raise ValueError("destination is occupied by an unrelated entry")
    forward = []
    while pending:
        ready = sorted(key for key, (_, _, dst) in pending.items() if dst not in pending)
        if not ready:
            raise ValueError("rename cycle requires separately verified staging")
        for key in ready:
            a, b, _ = pending.pop(key)
            forward.append([a, b])
    return {"dry_run": True, "forward": forward,
            "reverse": [[b, a] for a, b in reversed(forward)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            raise ValueError("expected a regular input file")
        result = plan(json.loads(args.file.read_text(encoding="utf-8")))
    except (OSError, ValueError, RecursionError) as err:
        parser.exit(2, f"Error: {err}\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
