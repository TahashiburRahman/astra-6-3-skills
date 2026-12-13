"""Compare selected paths in a pre-redacted, synthetic or authorized JSON snapshot."""
import argparse
import json
from pathlib import Path

MISSING = object()
CONTAINER = object()


def unique_object(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("duplicate JSON key")
        data[key] = value
    return data


def read_path(data, path):
    for part in path:
        if not isinstance(data, dict) or part not in data:
            return MISSING
        data = data[part]
    return CONTAINER if isinstance(data, (dict, list)) else data


def compare(data):
    if not isinstance(data, dict) or set(data) != {"expected", "observed", "paths"}:
        raise ValueError("expected, observed and paths are required")
    paths, expected, observed = data["paths"], data["expected"], data["observed"]
    if not isinstance(expected, dict) or not isinstance(observed, dict):
        raise ValueError("expected and observed snapshots must be objects")
    if not isinstance(paths, list) or not 1 <= len(paths) <= 100:
        raise ValueError("supply 1–100 named scalar paths")
    result = []
    seen = set()
    for path in paths:
        if (not isinstance(path, list) or not 1 <= len(path) <= 12
                or not all(isinstance(s, str) and 0 < len(s) <= 80 and s.strip() for s in path)):
            raise ValueError("invalid path")
        key = tuple(path)
        if key in seen:
            raise ValueError("duplicate selected path")
        seen.add(key)
        a, b = read_path(expected, path), read_path(observed, path)
        if a is CONTAINER or b is CONTAINER:
            status = "non-scalar"
        elif a is MISSING and b is MISSING:
            status = "missing-both"
        elif a is MISSING:
            status = "missing-expected"
        elif b is MISSING:
            status = "missing-observed"
        elif type(a) is not type(b):
            status = "type-changed"
        else:
            status = "matched" if a == b else "value-changed"
        result.append({"path": path, "status": status})
    return result


def reject_constant(_):
    raise ValueError("nonfinite JSON number")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            raise ValueError("expected a regular input file")
        result = compare(json.loads(args.file.read_text(encoding="utf-8"),
                                    parse_constant=reject_constant, object_pairs_hook=unique_object))
    except (OSError, ValueError, RecursionError) as err:
        parser.exit(2, f"Error: {type(err).__name__}; invalid comparison input\n")
    print(json.dumps(result, indent=2))
    return int(any(row["status"] != "matched" for row in result))


if __name__ == "__main__":
    raise SystemExit(main())
