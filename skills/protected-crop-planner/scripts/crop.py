"""Calculate exact-ratio crop rectangles without loading or editing images."""
import argparse
import json
from math import gcd
from pathlib import Path


def ints(item, length, allow_zero=False):
    if (not isinstance(item, list) or len(item) != length
            or any(type(n) is not int or not (0 if allow_zero else 1) <= n <= 100_000 for n in item)):
        raise ValueError(f"expected {length} bounded pixel integers")
    return item


def plan(data):
    if not isinstance(data, dict) or set(data) != {"canvas", "protect", "targets"}:
        raise ValueError("expected canvas, protect, and targets")
    width, height = ints(data["canvas"], 2)
    boxes, targets = data["protect"], data["targets"]
    if not isinstance(boxes, list) or not isinstance(targets, dict) or not targets:
        raise ValueError("protect must be a list and targets a nonempty object")
    safe = []
    for box in boxes:
        x, y, w, h = ints(box, 4, True)
        if not w or not h or x+w > width or y+h > height:
            raise ValueError("protected box is empty or outside canvas")
        safe.append((x, y, x+w, y+h))
    left = min((r[0] for r in safe), default=width//2)
    top = min((r[1] for r in safe), default=height//2)
    right = max((r[2] for r in safe), default=left)
    bottom = max((r[3] for r in safe), default=top)
    result = {}
    for label, ratio in targets.items():
        if not label.strip():
            raise ValueError("target labels must be nonempty")
        rw, rh = ints(ratio, 2)
        unit = gcd(rw, rh)
        rw, rh = rw//unit, rh//unit
        scale = min(width//rw, height//rh)
        w, h = scale*rw, scale*rh
        if not scale or w < right-left or h < bottom-top:
            result[label] = {"status":"recomposition-required"}
            continue
        xmin, xmax = max(0, right-w), min(left, width-w)
        ymin, ymax = max(0, bottom-h), min(top, height-h)
        x = min(max((left+right-w)//2, xmin), xmax)
        y = min(max((top+bottom-h)//2, ymin), ymax)
        result[label] = {"status":"fit", "crop":[x,y,w,h]}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            raise ValueError("expected a regular input file")
        report = plan(json.loads(args.file.read_text(encoding="utf-8")))
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps(report, indent=2))
    return int(any(item["status"] != "fit" for item in report.values()))


if __name__ == "__main__":
    raise SystemExit(main())
