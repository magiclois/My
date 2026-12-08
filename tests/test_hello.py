"""Unit tests for hello.py."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from hello import greet, greet_many  # noqa: E402


class GreetTests(unittest.TestCase):
    def test_default(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_named(self):
        self.assertEqual(greet("kqking"), "Hello, kqking!")

    def test_blank_falls_back(self):
        self.assertEqual(greet("   "), "Hello, world!")


class GreetManyTests(unittest.TestCase):
    def test_single_by_default(self):
        self.assertEqual(greet_many("lois"), ["Hello, lois!"])

    def test_repeats(self):
        self.assertEqual(greet_many("lois", 3), ["Hello, lois!"] * 3)

    def test_rejects_non_positive(self):
        for bad in (0, -1):
            with self.assertRaises(ValueError):
                greet_many("lois", bad)


if __name__ == "__main__":
    unittest.main()
