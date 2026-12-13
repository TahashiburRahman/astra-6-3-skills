"""Run from the repo: python -m unittest discover -s benchmarks/routing -v."""
from collections import Counter
import json
from pathlib import Path
import subprocess

import tempfile
import unittest

import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools import routing_eval as r


class RoutingTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog, cls.cases, cls.near = r.load()

    def test_fixture_covers_every_retained_skill_with_distinct_prompts(self):
        counts = Counter(case["skill"] for case in self.cases.values())
        self.assertEqual(len(self.catalog), 150)
        self.assertEqual(set(counts), set(self.catalog))
        self.assertEqual(set(counts.values()), {3})
        self.assertEqual(len(self.cases), 450)
        self.assertEqual(len({case["prompt"] for case in self.cases.values()}), 450)
        self.assertEqual(sum(c["source"].startswith("skills/") for c in self.cases.values()), 41)
        self.assertEqual(Counter(item["anchor"] for item in self.near),
                         Counter({key: 2 for key in self.catalog}))
        for anchor in self.catalog:
            targets = [self.cases[n["case"]]["skill"] for n in self.near if n["anchor"] == anchor]
            self.assertEqual(len(set(targets)), 2)
            self.assertNotIn(anchor, targets)

    def test_lexical_ties_and_abstention(self):
        ranks = r.lexical({"b": "reliable", "a": "reliable"},
                          {"q1": {"prompt": "reliable"}, "q2": {"prompt": "anything"}})
        self.assertEqual(ranks, {"q1": ["a", "b"], "q2": []})

    def test_report_accounts_for_all_cases_with_real_scores(self):
        data=json.loads(Path(__file__).with_name("catalog-used-v3.json").read_text())
        pinned={row["skill_id"]:row["description"] for row in data}
        self.assertEqual(set(pinned), set(self.catalog))
        rankings = r.lexical(pinned, self.cases)
        summary = r.summarize(self.cases, self.near, rankings)
        self.assertEqual(summary["positives"], dict(total=450, top1=249, top3=323, abstain=1))
        self.assertEqual(summary["near_misses"], dict(total=300, unique_queries=200,
                                                      correct_neighbor=136, false_anchor=8,
                                                      other_skill=156, abstain=0))
        self.assertEqual(sum(row["count"] for row in summary["collisions"]), 201)

    def test_export_blinds_gold_and_scores_known_rankings(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            keys = r.export(dest, self.catalog, self.cases, 42)
            predictions = dest / "predictions.jsonl"
            queries = [json.loads(line) for line in (dest / "queries.jsonl").read_text().splitlines()]
            self.assertEqual(len(queries), 450)
            self.assertTrue(all(set(row) == {"id", "prompt"} for row in queries))
            self.assertTrue(all(row["id"].startswith("p") and row["id"][1:].isdigit() for row in queries))
            predictions.write_text("".join(
                json.dumps({"id": key, "ranked": [self.cases[value]["skill"]]}) + "\n"
                for key, value in keys.items()
            ), encoding="utf-8")
            run = subprocess.check_output([sys.executable, str(r.ROOT / "tools/routing_eval.py"),
                                           "--predictions", str(predictions), "--seed", "42"], text=True)
            result = json.loads(run)
            self.assertEqual(result["mode"], "external-predictions")
            self.assertEqual(result["positives"]["top1"], 450)
            self.assertEqual(result["near_misses"]["correct_neighbor"], 300)

    def test_invalid_predictions_fail_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "predictions.jsonl"
            for line in ('{"id":"q","ranked":["a","a"]}', '{"id":"q","ranked":["z"]}',
                         '{"id":"x","ranked":[]}', ''):
                with self.subTest(line=line):
                    path.write_text(line, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        r.read_predictions(path, {"q"}, {"a": "A"})


if __name__ == "__main__":
    unittest.main()
