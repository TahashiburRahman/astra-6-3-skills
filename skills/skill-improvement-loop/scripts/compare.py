"""Summarize externally graded paired cases; does not run or grade models."""
import argparse
import json
from pathlib import Path

GRADES = ("pass", "fail", "unknown")
FIELDS = {"id", "baseline", "candidate", "critical", "holdout"}


def summarize(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty array of graded cases")
    issues, gains, regressions, unknown, critical = [], [], [], [], []
    holdout_complete = 0
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != FIELDS:
            raise ValueError("invalid case fields")
        key = row["id"]
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError("case IDs must be nonempty and unique")
        seen.add(key)
        if any(type(row[k]) is not bool for k in ("critical", "holdout")):
            raise ValueError("critical and holdout flags must be booleans")
        old, new = row["baseline"], row["candidate"]
        if old not in GRADES or new not in GRADES:
            raise ValueError("grades must be pass, fail, or unknown")
        if "unknown" in (old, new):
            unknown.append(key)
        elif row["holdout"]:
            holdout_complete += 1
        if old == "fail" and new == "pass":
            gains.append(key)
        if old == "pass" and new == "fail":
            regressions.append(key)
        if row["critical"] and new != "pass":
            critical.append(key)
    if regressions:
        issues.append("regression")
    if critical:
        issues.append("critical-not-passing")
    if unknown:
        issues.append("unpaired-result")
    if not holdout_complete:
        issues.append("no-complete-holdout")
    if not gains:
        issues.append("no-paired-gain")
    return {"disposition": "hold" if issues else "eligible-for-human-review",
            "reasons": issues, "gains": gains, "regressions": regressions,
            "incomplete_pairs": unknown, "critical_not_passing": critical,
            "complete_holdouts": holdout_complete}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            raise ValueError("expected a regular input file")
        result = summarize(json.loads(args.file.read_text(encoding="utf-8")))
    except (OSError, ValueError, RecursionError) as err:
        parser.exit(2, f"Error: {err}\n")
    print(json.dumps(result, indent=2))
    return int(result["disposition"] == "hold")


if __name__ == "__main__":
    raise SystemExit(main())
