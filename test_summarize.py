import csv
import io
import re
import unittest

from summarize import DATA, HEADER, summarize


def fixture(rows):
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(HEADER)
    writer.writerows(rows)
    stream.seek(0)
    return stream


class OutcomeTests(unittest.TestCase):
    def test_released_counts(self):
        with DATA.open(encoding="utf-8", newline="") as stream:
            result = summarize(stream)
        self.assertEqual(result, {
            "runs": 105, "conditions": 83,
            "correct": 186, "wrong": 97, "excluded": 32,
            "complete_runs": 88, "complete_conditions": 72,
            "repeated_complete_conditions": 13,
            "all_wrong_runs": 9, "all_wrong_conditions": 4,
            "all_wrong_counts": [3, 3, 2, 1],
        })

    def test_release_contains_only_expected_fields(self):
        lines = DATA.read_text(encoding="ascii").splitlines()
        self.assertEqual(lines[0], "run_id,condition_id,model,status")
        self.assertEqual(len(lines), 316)
        key = r"[bcdfghjklmnpqrstvwxyz]{14}"
        schema = re.compile(rf"{key},{key},[ABC],(correct|wrong|excluded)")
        for row in lines[1:]:
            self.assertIsNotNone(schema.fullmatch(row))

    def test_repeats_exclusions_and_mixed_outcomes(self):
        rows = []
        for run, condition, states in [
            ("first", "same", ["wrong"] * 3),
            ("second", "same", ["wrong"] * 3),
            ("third", "other", ["wrong", "excluded", "wrong"]),
            ("fourth", "mixed", ["correct", "wrong", "wrong"]),
        ]:
            rows.extend((run, condition, m, s) for m, s in zip("ABC", states))
        result = summarize(fixture(sorted(rows, key=lambda row: row[2])))
        self.assertEqual(result["complete_runs"], 3)
        self.assertEqual(result["complete_conditions"], 2)
        self.assertEqual(result["all_wrong_runs"], 2)
        self.assertEqual(result["all_wrong_conditions"], 1)
        self.assertEqual(result["excluded"], 1)

    def test_invalid_rows_fail_closed(self):
        start = [("one", "sample", m, "wrong") for m in "AB"]
        for final in [[], [("one", "sample", "A", "wrong")],
                      [("one", "different", "C", "correct")],
                      [("one", "sample", "C", "")],
                      [("one", "sample", "C", "wrong", "extra")]]:
            with self.subTest(final=final), self.assertRaises(ValueError):
                summarize(fixture(start + final))


if __name__ == "__main__":
    unittest.main()
