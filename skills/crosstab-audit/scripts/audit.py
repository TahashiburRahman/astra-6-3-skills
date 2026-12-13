"""Audit two-group rate comparisons using explicit counts, no network or writes."""
import argparse
from fractions import Fraction
import json
from pathlib import Path


def pairs(items):
    result = {}
    for k, v in items:
        if k in result:
            raise ValueError(f"duplicate JSON key: {k}")
        result[k] = v
    return result


def audit(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty list of strata")
    seen = set()
    a_n = a_d = b_n = b_d = 0
    view, deltas = [], []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"stratum", "a", "b"}:
            raise ValueError("each row must contain stratum, a and b")
        label = row["stratum"]
        if not isinstance(label, str) or not label.strip() or label in seen:
            raise ValueError("stratum labels must be nonempty and unique")
        seen.add(label)
        for side in ("a", "b"):
            pair = row[side]
            if (not isinstance(pair, list) or len(pair) != 2
                    or any(type(v) is not int for v in pair)
                    or not 0 <= pair[0] <= pair[1] or pair[1] <= 0):
                raise ValueError("counts must be [successes, positive_denominator]")
        x, y = row["a"]
        z, w = row["b"]
        a_n, a_d, b_n, b_d = a_n + x, a_d + y, b_n + z, b_d + w
        a, b = Fraction(x, y), Fraction(z, w)
        deltas.append(a - b)
        view.append({"stratum": label, "a_counts": [x, y], "b_counts": [z, w],
                     "a_rate": str(a), "b_rate": str(b), "a_minus_b": str(a-b)})
    pa, pb = Fraction(a_n, a_d), Fraction(b_n, b_d)
    return {"strata": view, "pooled": {"a_counts": [a_n, a_d], "b_counts": [b_n, b_d],
                                      "a_rate": str(pa), "b_rate": str(pb)},
            "equal_stratum_a_minus_b": str(sum(deltas) / len(deltas)),
            "strict_reversal": all((pa - pb) * d < 0 for d in deltas)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            raise ValueError("expected a regular input file")
        rows = json.loads(args.file.read_text(encoding="utf-8"), object_pairs_hook=pairs)
        print(json.dumps(audit(rows), indent=2, ensure_ascii=False))
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
