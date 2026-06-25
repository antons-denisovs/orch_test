import sys
import pathlib

# Ensure demo/ is on sys.path so the 'calculator' package is importable
# regardless of whether the tests are invoked via pytest or unittest discover.
_demo_dir = pathlib.Path(__file__).resolve().parent.parent
if str(_demo_dir) not in sys.path:
    sys.path.insert(0, str(_demo_dir))

import unittest

from calculator.operations import add, subtract, multiply, divide


class TestAdd(unittest.TestCase):
    def test_two_positive_floats(self):
        self.assertAlmostEqual(add(1.5, 2.5), 4.0)

    def test_positive_and_negative(self):
        self.assertAlmostEqual(add(3.0, -1.0), 2.0)

    def test_zeros(self):
        self.assertAlmostEqual(add(0.0, 0.0), 0.0)

    def test_two_negatives(self):
        self.assertAlmostEqual(add(-2.0, -3.0), -5.0)


class TestSubtract(unittest.TestCase):
    def test_basic(self):
        self.assertAlmostEqual(subtract(10.0, 3.5), 6.5)

    def test_result_negative(self):
        self.assertAlmostEqual(subtract(1.0, 5.0), -4.0)

    def test_zero_subtrahend(self):
        self.assertAlmostEqual(subtract(7.0, 0.0), 7.0)

    def test_both_negative(self):
        self.assertAlmostEqual(subtract(-3.0, -1.0), -2.0)


class TestMultiply(unittest.TestCase):
    def test_two_positive_floats(self):
        self.assertAlmostEqual(multiply(3.0, 4.0), 12.0)

    def test_by_zero(self):
        self.assertAlmostEqual(multiply(5.0, 0.0), 0.0)

    def test_negative_times_positive(self):
        self.assertAlmostEqual(multiply(-2.0, 3.0), -6.0)

    def test_two_negatives(self):
        self.assertAlmostEqual(multiply(-3.0, -4.0), 12.0)


class TestDivide(unittest.TestCase):
    def test_exact_result(self):
        self.assertAlmostEqual(divide(10.0, 4.0), 2.5)

    def test_integer_inputs(self):
        self.assertAlmostEqual(divide(9.0, 3.0), 3.0)

    def test_negative_dividend(self):
        self.assertAlmostEqual(divide(-6.0, 2.0), -3.0)

    def test_negative_divisor(self):
        self.assertAlmostEqual(divide(6.0, -2.0), -3.0)

    def test_zero_dividend(self):
        self.assertAlmostEqual(divide(0.0, 5.0), 0.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as ctx:
            divide(5.0, 0)
        self.assertIn("zero", str(ctx.exception).lower())

    def test_divide_by_zero_error_message(self):
        with self.assertRaises(ValueError) as ctx:
            divide(0.0, 0.0)
        self.assertEqual(str(ctx.exception), "Division by zero is not allowed.")


if __name__ == "__main__":
    unittest.main()
