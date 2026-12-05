"""Unit tests for calculator.py (run: python -m unittest -v)."""
import unittest

import calculator  # noqa: F401


class TestCalculator(unittest.TestCase):
    def test_module_imports(self):
        self.assertIsNotNone(calculator)


if __name__ == "__main__":
    unittest.main()
