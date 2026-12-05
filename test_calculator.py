"""Unit tests for calculator.py (run: python -m unittest -v)."""
import unittest

from calculator import add, divide, multiply, subtract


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


class TestMultiply(unittest.TestCase):
    def test_multiply_positive_numbers(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_negative_number(self):
        self.assertEqual(multiply(-2, 5), -10)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(7, 0), 0)


class TestDivide(unittest.TestCase):
    def test_divide_exact(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_float_result(self):
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            divide(1, 0)


if __name__ == "__main__":
    unittest.main()
