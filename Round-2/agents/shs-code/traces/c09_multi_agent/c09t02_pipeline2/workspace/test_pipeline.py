"""Unit tests for parser, analyzer, reporter, and the wired pipeline."""

import unittest

from parser import parse
from analyzer import stats
from reporter import format_stats
from main import run


class TestParser(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(parse(""), [])
        self.assertEqual(parse("   "), [])
        self.assertEqual(parse(None), [])

    def test_comma(self):
        self.assertEqual(parse("1,2,3"), [1, 2, 3])

    def test_space(self):
        self.assertEqual(parse("1 2 3"), [1, 2, 3])

    def test_mixed(self):
        self.assertEqual(parse("1, 2 3,4"), [1, 2, 3, 4])

    def test_negatives(self):
        self.assertEqual(parse("-1, -2, 3"), [-1, -2, 3])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse("1,abc")


class TestAnalyzer(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(
            stats([]), {"count": 0, "sum": 0, "max": None, "min": None}
        )

    def test_populated(self):
        self.assertEqual(
            stats([3, 1, 4, 1, 5]),
            {"count": 5, "sum": 14, "max": 5, "min": 1},
        )

    def test_single(self):
        self.assertEqual(
            stats([7]), {"count": 1, "sum": 7, "max": 7, "min": 7}
        )


class TestReporter(unittest.TestCase):
    def test_populated(self):
        s = {"count": 3, "sum": 6, "max": 3, "min": 1}
        self.assertEqual(format_stats(s), "count=3 sum=6 max=3 min=1")

    def test_empty(self):
        s = {"count": 0, "sum": 0, "max": None, "min": None}
        self.assertEqual(
            format_stats(s), "count=0 sum=0 max=None min=None"
        )


class TestPipeline(unittest.TestCase):
    def test_run(self):
        self.assertEqual(run("1, 2 3"), "count=3 sum=6 max=3 min=1")

    def test_run_empty(self):
        self.assertEqual(run(""), "count=0 sum=0 max=None min=None")


if __name__ == "__main__":
    unittest.main()
