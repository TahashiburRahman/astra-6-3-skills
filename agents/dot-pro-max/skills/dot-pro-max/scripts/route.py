"""Astra Pro Max: offline helper budget planner; no tool launches or writes."""
from argparse import ArgumentParser
import json

PAIRS = {
    "research": ("researcher", "independent_reviewer"),
    "build": ("builder", "qa_tester"),
    "release": ("qa_tester", "defensive_reviewer"),
    "docs": ("qa_tester", "docs_writer"),
    "plan": ("planner", "handoff_editor"),
}
LENSES = ("evidence_first", "edge_case_first", "alternate_method", "smallest_usable", "acceptance_first")


def route(kind, slots, verify=False, council=False, solo=False):
    mode = "council" if council else "verify" if verify or kind in ("build", "release") else "quick"
    shortlist = LENSES if mode == "council" else PAIRS.get(kind, ()) if mode == "verify" else ()
    selected = shortlist[:max(0, slots)] if not solo else ()
    return {
        "mode": mode,
        "suggested_helpers": list(selected),
        "lead_owned": True,
        "independent_review_available": bool(selected),
        "release_checklist_required": kind == "release",
        "authorizes_external_action": False,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("question", *PAIRS))
    parser.add_argument("--parallel-slots", type=int, default=0)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--council", action="store_true", help="Only if the user explicitly requested Council")
    parser.add_argument("--solo", action="store_true", help="No worker calls, even if available")
    args = parser.parse_args()
    if args.parallel_slots < 0:
        parser.error("parallel slots cannot be negative")
    print(json.dumps(route(args.kind, args.parallel_slots, args.verify, args.council, args.solo)))


if __name__ == "__main__":
    main()
