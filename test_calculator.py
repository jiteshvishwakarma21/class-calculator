"""Unit tests for calculator.py (run: python -m unittest -v)."""
import unittest

from calculator import add, subtract


class TestAdd(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-4, -6), -10)

    def test_add_floats(self):
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)


class TestSubtract(unittest.TestCase):
    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_subtract_gives_negative(self):
        self.assertEqual(subtract(3, 5), -2)

    def test_subtract_floats(self):
        self.assertAlmostEqual(subtract(1.5, 0.5), 1.0)


if __name__ == "__main__":
    unittest.main()
