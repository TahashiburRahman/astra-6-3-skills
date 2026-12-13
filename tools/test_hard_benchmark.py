import unittest
from hard_benchmark import score,slice_proof


class BenchmarkGraderTest(unittest.TestCase):
    def test_hidden_cases_and_unsafe_ast(self):
        self.assertTrue(slice_proof("visible[offset:offset + limit]"))
        self.assertFalse(slice_proof("visible[offset:limit]"))
        self.assertFalse(slice_proof("open('unrelated')"))

    def test_partial_and_strict_boolean(self):
        fixture={"expected":{"ok":True,"n":3}}
        self.assertEqual(score(fixture,{"ok":1,"n":3}),50)
        self.assertEqual(score(fixture,{"ok":True,"n":3}),100)
        self.assertEqual(score(fixture,None),0)


if __name__=="__main__":
    unittest.main()
