"""Validate, run, export, or externally score the offline routing benchmark."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "benchmarks/routing/cases.txt"
WORDS = re.compile(r"[a-z0-9]+")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
STOP = set(("a an and are as at be by can for from has have how in is it its "
            "me my of on or our should that the their them these they this to "
            "use using want we when where which who why will with without "
            "would you your").split())


def catalog(root):
    """Read only each retained skill's actual name and description."""
    result = {}
    for path in sorted((root / "skills").glob("*/SKILL.md")):
        parts = path.read_text(encoding="utf-8").split("---", 2)
        if len(parts) != 3 or parts[0]:
            raise ValueError(f"No frontmatter in {path}")
        metadata = dict(line.split(": ", 1) for line in parts[1].strip().splitlines()
                        if ": " in line)
        name, description = metadata.get("name", ""), metadata.get("description", "")
        if name != path.parent.name or not SLUG.fullmatch(name) or not description:
            raise ValueError(f"Invalid name or description in {path}")
        result[name] = description
    if not result:
        raise ValueError("Empty skill catalog")
    return result


def source_prompt(root, skill):
    path = root / "skills" / skill / "examples.md"
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("Prompt: "):
            value = line.removeprefix("Prompt: ").strip()
            if len(value) > 1 and (value[0], value[-1]) in {('"', '"'), ("“", "”")}:
                value = value[1:-1]
            return value, path.relative_to(root).as_posix()
    raise ValueError(f"No seed prompt in {path}")


def load(root=ROOT, fixture=FIXTURE):
    descriptions = catalog(root)
    # Keep the frozen v3 regression corpus on its original skill-name cohort.
    if fixture.resolve() == (root / "benchmarks/routing/cases.txt").resolve():
        pinned_file = fixture.with_name("catalog-used-v3.json")
        if pinned_file.is_file():
            pinned = {row["skill_id"] for row in json.loads(pinned_file.read_text(encoding="utf-8"))}
            if missing := pinned - descriptions.keys():
                raise ValueError(f"Missing historical skills or redirects for {sorted(missing)}")
            descriptions = {name: text for name, text in descriptions.items() if name in pinned}
    positives, neighbors, seen = {}, {}, set()
    for number, line in enumerate(fixture.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        fields = [field.strip() for field in line.split("|")]
        if len(fields) != 6:
            raise ValueError(f"{fixture}:{number}: expected six fields")
        skill, left, right, *prompts = fields
        if skill in neighbors or len({skill, left, right}) != 3 or not all(
                name in descriptions for name in (skill, left, right)):
            raise ValueError(f"{fixture}:{number}: repeated or unknown skill/neighbor")
        neighbors[skill] = (left, right)
        for i, prompt in enumerate(prompts, 1):
            source = "benchmark-authored"
            if prompt == "@" or prompt.startswith("@ "):
                example, path = source_prompt(root, skill)
                suffix = prompt[1:].strip()
                prompt = f"{example} {suffix}" if suffix else example
                source = path + (" + clarification" if suffix else "")
            normalized = " ".join(WORDS.findall(prompt.casefold()))
            if len(normalized.split()) < 5 or normalized in seen:
                raise ValueError(f"{fixture}:{number}: short or duplicate prompt: {prompt!r}")
            if skill in prompt.casefold():
                raise ValueError(f"{fixture}:{number}: gold slug in prompt")
            seen.add(normalized)
            case_id = f"{skill}:{i}"
            positives[case_id] = dict(id=case_id, skill=skill, prompt=prompt, source=source)
    if set(neighbors) != set(descriptions):
        raise ValueError(f"Missing fixtures for {sorted(set(descriptions) - set(neighbors))}")
    # Each directed near miss chooses a fixed scenario slot from the expected
    # neighbor. Reusing prompts makes anchor comparisons correlated by design.
    near = [
        dict(anchor=anchor, case=f"{expected}:{slot}")
        for anchor, pair in sorted(neighbors.items())
        for slot, expected in zip((2, 3), pair)
    ]
    return descriptions, positives, near


def terms(value):
    return set(WORDS.findall(value.casefold())) - STOP


def lexical(descriptions, cases):
    """Binary weighted overlap (name 2, description 1), no learned coefficients."""
    names = {name: terms(name) for name in descriptions}
    defs = {name: terms(text) for name, text in descriptions.items()}
    frequencies = Counter(t for name in names for t in names[name] | defs[name])
    weights = {t: 1 + math.log((len(names) + 1) / (df + 1)) for t, df in frequencies.items()}
    rankings = {}
    for key, case in cases.items():
        words = terms(case["prompt"])
        scores = [
            (2 * sum(weights[t] for t in sorted(words & names[name]))
             + sum(weights[t] for t in sorted(words & defs[name])), name)
            for name in descriptions
        ]
        scores.sort(key=lambda item: (-item[0], item[1]))
        rankings[key] = [name for score, name in scores if score > 0]
    return rankings


def read_predictions(path, ids, descriptions):
    predictions = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        row = json.loads(line)
        if not isinstance(row, dict):
            raise ValueError(f"Prediction {number}: expected an object")
        case_id = row.get("id")
        if not isinstance(case_id, str) or case_id not in ids or case_id in predictions:
            raise ValueError(f"Prediction {number}: unknown or repeated case id")
        ranked = row.get("ranked")
        if not isinstance(ranked, list) or any(
                not isinstance(name, str) or name not in descriptions for name in ranked
        ) or len(set(ranked)) != len(ranked):
            raise ValueError(f"Prediction {number}: invalid skill list")
        predictions[case_id] = ranked
    if set(predictions) != set(ids):
        raise ValueError(f"Missing {len(set(ids) - set(predictions))} predictions")
    return predictions


def summarize(cases, near, rankings):
    top = {key: choices[0] if choices else None for key, choices in rankings.items()}
    errors = Counter()
    examples = {}
    for key, case in cases.items():
        expected = case["skill"]
        if top[key] != expected:
            pair = expected, top[key]
            errors[pair] += 1
            examples.setdefault(pair, case["prompt"])
    collisions = [dict(expected=pair[0], predicted=pair[1], count=count, example=examples[pair])
                  for pair, count in sorted(errors.items(), key=lambda x: (-x[1], x[0][0], x[0][1] or ""))]
    near_gold = near_anchor = near_other = near_abstain = 0
    near_errors = []
    for item in near:
        key, anchor = item["case"], item["anchor"]
        expected, observed = cases[key]["skill"], top[key]
        if observed == expected:
            near_gold += 1
        elif observed == anchor:
            near_anchor += 1
            near_errors.append(dict(anchor=anchor, expected=expected, prompt=cases[key]["prompt"]))
        elif observed is None:
            near_abstain += 1
        else:
            near_other += 1
    return dict(
        skills=len({row["skill"] for row in cases.values()}),
        source_counts=dict(Counter(
            "benchmark-authored" if c["source"] == "benchmark-authored"
            else "example + clarification" if c["source"].endswith(" + clarification")
            else "example verbatim (outer quotes removed)" for c in cases.values())),
        positives=dict(total=len(cases), top1=len(cases)-sum(errors.values()),
                       top3=sum(c["skill"] in rankings[key][:3] for key, c in cases.items()),
                       abstain=sum(value is None for value in top.values())),
        near_misses=dict(total=len(near), unique_queries=len({n["case"] for n in near}),
                         correct_neighbor=near_gold, false_anchor=near_anchor,
                         other_skill=near_other, abstain=near_abstain),
        collisions=collisions,
        false_anchor_examples=near_errors,
    )


def dump(destination, data):
    destination.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def export_order(descriptions, cases, seed):
    rng = random.Random(seed)
    catalog_rows = [dict(skill_id=key, description=value) for key, value in descriptions.items()]
    rng.shuffle(catalog_rows)
    order = list(cases)
    rng.shuffle(order)
    return catalog_rows, {f"p{i:04}": key for i, key in enumerate(order, 1)}


def export(destination, descriptions, cases, seed):
    destination.mkdir(parents=True, exist_ok=True)
    catalog_rows, keys = export_order(descriptions, cases, seed)
    dump(destination / "catalog.json", catalog_rows)
    dump(destination / "local-id-key.json", keys)
    with (destination / "queries.jsonl").open("w", encoding="utf-8") as handle:
        for blind, original in keys.items():
            handle.write(json.dumps({"id": blind, "prompt": cases[original]["prompt"]},
                                    ensure_ascii=False) + "\n")
    return keys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--export", type=Path, metavar="DIR")
    modes.add_argument("--predictions", type=Path, metavar="JSONL")
    parser.add_argument("--catalog-snapshot", type=Path, help="Use recorded descriptions rather than current sources")
    parser.add_argument("--seed", type=int, default=30, help="Export shuffle seed (default 30)")
    args = parser.parse_args()
    try:
        descriptions, cases, near = load()
        if args.catalog_snapshot:
            source = json.loads(args.catalog_snapshot.read_text(encoding="utf-8"))
            pinned = {row["skill_id"]: row["description"] for row in source}
            if len(pinned) != len(source) or set(pinned) != set(descriptions):
                raise ValueError("Catalog snapshot must match current skill IDs exactly")
            descriptions = {name: pinned[name] for name in descriptions}
        if args.export:
            export(args.export, descriptions, cases, args.seed)
            return 0
        if args.predictions:
            # Recreate the export's transparent ID mapping from the pinned seed.
            _, keys = export_order(descriptions, cases, args.seed)
            raw = read_predictions(args.predictions, keys, descriptions)
            rankings = {keys[blind]: ranking for blind, ranking in raw.items()}
        else:
            rankings = lexical(descriptions, cases)
        summary = summarize(cases, near, rankings)
        summary["mode"] = "external-predictions" if args.predictions else "lexical-baseline"
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
