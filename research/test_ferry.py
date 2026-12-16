import unittest

from ferry import BOARDS, check, compare, earliest


class FerryTests(unittest.TestCase):
    def test_keys(self):
        self.assertEqual([earliest(b) for b in BOARDS.values()], ["Oak", "Bay", "Oak"])

    def test_ambiguous(self):
        for board in [(), (("Oak", "08:03"), ("Bay", "08:03"))]:
            with self.assertRaises(ValueError):
                earliest(board)

    def test_reversal_and_invariance(self):
        for name, changed in [("times exchanged", False), ("rows exchanged", True)]:
            scores = compare(name)
            self.assertEqual(sum(r["edit_correct"] for r in scores), 2)
            self.assertEqual(sum(r["both_correct"] for r in scores), 0)
            self.assertEqual(sum(r["relation_held"] for r in scores), 1)
            for row in scores:
                if row["edit_correct"]:
                    self.assertEqual(row["answer_changed"], changed)
                else:
                    self.assertTrue(row["relation_held"])

    def test_both_correct_implies_relation(self):
        for target in ["Bay", "Oak"]:
            pair = check("Oak", target, "Oak", target)
            self.assertTrue(pair["both_correct"] and pair["relation_held"])

    def test_relation_alone_never_suffices(self):
        for pair in [check("Oak", "Bay", "Bay", "Oak"),
                     check("Oak", "Oak", "Bay", "Bay")]:
            self.assertTrue(pair["relation_held"])
            self.assertFalse(pair["original_correct"] or pair["edit_correct"])
