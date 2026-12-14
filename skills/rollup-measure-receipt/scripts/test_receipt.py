import copy
import unittest

from receipt import make_receipt


class ReceiptTest(unittest.TestCase):
    def setUp(self):
        self.src = {"parent": "Week Q", "cutoff": 9, "children": ["bru", "elm"],
                    "subjects": ["r1", "r2"], "rows": [
            {"child": "bru", "amount": "1.50", "ratio": {"n": 9, "d": 10},
             "identities": ["a", "b"], "closing": [
                {"subject": "r1", "tick": 4, "value": 7}, {"subject": "r2", "tick": 4, "value": 8}]},
            {"child": "elm", "amount": 3, "ratio": {"n": 1, "d": 90},
             "identities": ["b", "c"], "closing": [
                {"subject": "r1", "tick": 8, "value": 5}, {"subject": "r2", "tick": 8, "value": 9},
                {"subject": "r2", "tick": 10, "value": 99}]}]}

    def test_expected(self):
        result = make_receipt(self.src)
        self.assertEqual(result["additive"]["exact"], "9/2")
        self.assertEqual(result["ratio"], {"status": "computed", "n": 10, "d": 100, "exact": "1/10"})
        self.assertEqual(result["distinct"], {"status": "computed", "count": 3, "ids": ["a", "b", "c"]})
        self.assertEqual(result["closing"]["exact"], "14")
        self.assertEqual(result["closing"]["sources"]["r2"], {"exact": "9", "tick": 8, "children": ["elm"]})

    def test_exact_and_order_invariant(self):
        copy_src = copy.deepcopy(self.src)
        copy_src["rows"].reverse()
        self.assertEqual(make_receipt(copy_src), make_receipt(self.src))

    def test_absence_is_not_empty(self):
        self.src["rows"][0].pop("identities")
        self.src["rows"][1]["identities"] = []
        self.assertEqual(make_receipt(self.src)["distinct"], {"status": "unresolved", "missing_children": ["bru"]})

    def test_conflicting_tie_and_missing_subject(self):
        self.src["rows"][0]["closing"].append({"subject": "r1", "tick": 8, "value": 6})
        self.src["subjects"].append("r3")
        answer = make_receipt(self.src)["closing"]
        self.assertEqual(answer["conflicting_subjects"], ["r1"])
        self.assertEqual(answer["missing_subjects"], ["r3"])
        self.assertNotIn("exact", answer)

    def test_undefined_denominator_and_blank(self):
        for row in self.src["rows"]:
            row["ratio"] = {"n": 0, "d": 0}
        self.assertEqual(make_receipt(self.src)["ratio"], {"status": "undefined", "n": 0, "d": 0})
        self.src["rows"][1]["amount"] = 3.0
        with self.assertRaisesRegex(ValueError, "exact decimal"):
            make_receipt(self.src)

    def test_repeated_child(self):
        self.src["rows"].append(self.src["rows"][0])
        with self.assertRaisesRegex(ValueError, "repeated child"):
            make_receipt(self.src)


if __name__ == "__main__":
    unittest.main()
