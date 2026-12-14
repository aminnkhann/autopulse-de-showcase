import unittest

from summary import summarize


class SummaryTests(unittest.TestCase):
    def test_aggregation(self):
        self.assertEqual(summarize([("1", "B", 2), ("2", "A", 3),
                                    ("3", "B", 4)]), {"A": 3, "B": 6})

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            summarize([("1", "A", 2), ("1", "A", 2)])

    def test_invalid_units(self):
        for value in (-1, True, 1.5, "2"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                summarize([("1", "A", value)])

    def test_empty(self):
        self.assertEqual(summarize([]), {})


if __name__ == "__main__":
    unittest.main()
