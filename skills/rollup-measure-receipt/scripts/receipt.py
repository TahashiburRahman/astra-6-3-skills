"""Compute a bounded rollup receipt without inventing missing data."""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import re


def ids(values, label):
    if (type(values) is not list
            or any(type(v) is not str or not v.strip() for v in values)
            or len(set(values)) != len(values)):
        raise ValueError(f"{label} must contain distinct nonempty IDs")
    return set(values)


def exact(value):
    if type(value) is int:
        return Fraction(value)
    if type(value) is str and re.fullmatch(r"[+-]?\d+(?:\.\d+)?", value):
        return Fraction(value)
    raise ValueError("expected integer or exact decimal string")


def make_receipt(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object")
    children = ids(data["children"], "children")
    subjects = ids(data["subjects"], "subjects")
    parent, cutoff, rows = data["parent"], data["cutoff"], data["rows"]
    if (not children or type(cutoff) is not int or type(rows) is not list
            or type(parent) is not str or not parent.strip()):
        raise ValueError("parent, cutoff, children or rows missing or invalid")
    keyed = {}
    for row in rows:
        child = row["child"]
        if child not in children or child in keyed:
            raise ValueError(f"unexpected or repeated child {child!r}")
        keyed[child] = row

    def missing(field):
        return sorted(c for c in children if field not in keyed.get(c, {}))

    def complete(field, compute):
        gaps = missing(field)
        return {"status": "unresolved", "missing_children": gaps} if gaps else compute()

    def additive():
        total = sum((exact(row["amount"]) for row in keyed.values()), Fraction(0))
        return {"status": "computed", "exact": str(total)}

    def ratio():
        n = d = 0
        for row in keyed.values():
            src = row["ratio"]
            num, den = src["n"], src["d"]
            if type(num) is not int or type(den) is not int or not 0 <= num <= den:
                raise ValueError("invalid ratio components")
            n += num
            d += den
        answer = {"status": "computed" if d else "undefined", "n": n, "d": d}
        if d:
            answer["exact"] = str(Fraction(n, d))
        return answer

    def distinct():
        members = sorted(set().union(*(ids(row["identities"], "identities") for row in keyed.values())))
        return {"status": "computed", "count": len(members), "ids": members}

    def closing():
        events = {subject: [] for subject in subjects}
        for child, row in keyed.items():
            if type(row["closing"]) is not list:
                raise ValueError("closing observations must be a list")
            for item in row["closing"]:
                subject, tick, value = item["subject"], item["tick"], exact(item["value"])
                if subject not in subjects or type(tick) is not int:
                    raise ValueError("invalid subject or tick")
                if tick <= cutoff:
                    events[subject].append((tick, value, child))
        receipt, missing_subjects, conflicting = {}, [], []
        total = Fraction(0)
        for subject, items in sorted(events.items()):
            if not items:
                missing_subjects.append(subject)
                continue
            latest = max(tick for tick, _, _ in items)
            wins = [(value, child) for tick, value, child in items if tick == latest]
            values = {value for value, _ in wins}
            if len(values) != 1:
                conflicting.append(subject)
                continue
            value = values.pop()
            total += value
            receipt[subject] = {"tick": latest, "exact": str(value),
                                "children": sorted({child for _, child in wins})}
        answer = {"status": "unresolved" if missing_subjects or conflicting else "computed",
                  "sources": receipt}
        if answer["status"] == "computed":
            answer["exact"] = str(total)
        else:
            answer.update(missing_subjects=missing_subjects, conflicting_subjects=conflicting)
        return answer

    return {"parent": parent, "cutoff": cutoff, "additive": complete("amount", additive),
            "ratio": complete("ratio", ratio), "distinct": complete("identities", distinct),
            "closing": complete("closing", closing)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = make_receipt(json.loads(args.input.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
