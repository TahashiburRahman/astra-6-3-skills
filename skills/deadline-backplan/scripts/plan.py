"""Compute latest starts in a simple dependency graph; reads one JSON file."""
import argparse
import heapq
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path


def instant(value):
    if not isinstance(value, str) or "T" not in value:
        raise ValueError("timestamps must be ISO 8601 date-time with explicit offset")
    parsed = datetime.fromisoformat(value)
    if parsed.utcoffset() is None:
        raise ValueError("timestamps must have an explicit UTC offset")
    return parsed.astimezone(timezone.utc)


def build(data):
    if not isinstance(data, dict) or not {"deadline", "tasks"} <= data.keys() or data.keys() - {"deadline", "tasks", "as_of"}:
        raise ValueError("expected deadline, tasks, and optional as_of")
    due = instant(data["deadline"])
    now = instant(data["as_of"]) if "as_of" in data else None
    rows = data["tasks"]
    if not isinstance(rows, list) or not rows:
        raise ValueError("tasks must be a nonempty list")
    durations, parents = {}, {}
    for row in rows:
        if not isinstance(row, dict) or not {"id", "minutes"} <= row.keys() or row.keys() - {"id", "minutes", "after"}:
            raise ValueError("expected id, minutes, and optional after per task")
        name, minutes, prev = row["id"], row["minutes"], row.get("after", [])
        if not isinstance(name, str) or not name.strip() or name in durations:
            raise ValueError("task IDs must be unique nonempty strings")
        if type(minutes) is not int or minutes < 0:
            raise ValueError("durations must be nonnegative integer minutes")
        if (not isinstance(prev, list) or not all(isinstance(x, str) for x in prev)
                or len(prev) != len(set(prev))):
            raise ValueError("after must list distinct prerequisite IDs")
        durations[name] = timedelta(minutes=minutes)
        parents[name] = prev
    children = {key: [] for key in durations}
    pending = {key: len(prev) for key, prev in parents.items()}
    for name, prev in parents.items():
        for parent in prev:
            if parent not in durations:
                raise ValueError(f"unknown prerequisite: {parent}")
            children[parent].append(name)
    ready = [k for k, n in pending.items() if n == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        key = heapq.heappop(ready)
        order.append(key)
        for child in children[key]:
            pending[child] -= 1
            if pending[child] == 0:
                heapq.heappush(ready, child)
    if len(order) != len(durations):
        raise ValueError("task dependencies contain a cycle")
    starts, ends = {}, {}
    for key in reversed(order):
        ends[key] = min((starts[x] for x in children[key]), default=due)
        starts[key] = ends[key] - durations[key]
    first = min(starts.values())
    return {"deadline_utc": due.isoformat(), "latest_project_start_utc": first.isoformat(),
            "remaining_margin_minutes": (first-now).total_seconds() / 60 if now is not None else None,
            "tasks": [{"id": k, "latest_start_utc": starts[k].isoformat(),
                       "latest_finish_utc": ends[k].isoformat()} for k in order]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        if not args.file.is_file():
            raise ValueError("expected a regular input file")
        result = build(json.loads(args.file.read_text(encoding="utf-8")))
    except (OSError, ValueError, OverflowError, RecursionError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
