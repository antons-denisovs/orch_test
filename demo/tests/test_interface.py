import sys
import pathlib

# Ensure demo/ is on sys.path so the 'calculator' package is importable
# regardless of whether the tests are invoked via pytest or unittest discover.
_demo_dir = pathlib.Path(__file__).resolve().parent.parent
if str(_demo_dir) not in sys.path:
    sys.path.insert(0, str(_demo_dir))

import contextlib
import io
import unittest
from unittest.mock import patch

from calculator.interface import parse_input, run_repl


class TestParseInput(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(parse_input("3 + 4"), (3.0, "+", 4.0))

    def test_subtraction_floats(self):
        self.assertEqual(parse_input("10.0 - 2.5"), (10.0, "-", 2.5))

    def test_multiplication(self):
        self.assertEqual(parse_input("6 * 7"), (6.0, "*", 7.0))

    def test_division(self):
        self.assertEqual(parse_input("10 / 4"), (10.0, "/", 4.0))

    def test_leading_trailing_whitespace(self):
        self.assertEqual(parse_input("  3 + 4  "), (3.0, "+", 4.0))

    def test_too_few_tokens_raises_value_error(self):
        with self.assertRaises(ValueError):
            parse_input("3 +")

    def test_single_token_raises_value_error(self):
        with self.assertRaises(ValueError):
            parse_input("42")

    def test_empty_string_raises_value_error(self):
        with self.assertRaises(ValueError):
            parse_input("")

    def test_too_many_tokens_raises_value_error(self):
        with self.assertRaises(ValueError):
            parse_input("3 + 4 5")

    def test_non_numeric_left_raises_value_error(self):
        with self.assertRaises(ValueError):
            parse_input("abc + 4")

    def test_non_numeric_right_raises_value_error(self):
        with self.assertRaises(ValueError):
            parse_input("3 + xyz")

    def test_both_non_numeric_raises_value_error(self):
        with self.assertRaises(ValueError):
            parse_input("abc + xyz")


class TestRunRepl(unittest.TestCase):
    def _capture_repl(self, inputs):
        """Run run_repl with a fixed sequence of inputs and return captured stdout."""
        buf = io.StringIO()
        with patch("calculator.interface.input", side_effect=iter(inputs)), \
                contextlib.redirect_stdout(buf):
            run_repl()
        return buf.getvalue()

    def test_valid_addition_produces_correct_result(self):
        output = self._capture_repl(["3 + 4", "quit"])
        self.assertIn("Result: 7", output)

    def test_valid_subtraction_produces_correct_result(self):
        output = self._capture_repl(["10.0 - 2.5", "quit"])
        self.assertIn("Result: 7.5", output)

    def test_valid_multiplication_produces_correct_result(self):
        output = self._capture_repl(["6 * 7", "quit"])
        self.assertIn("Result: 42", output)

    def test_valid_division_produces_correct_result(self):
        output = self._capture_repl(["10 / 4", "quit"])
        self.assertIn("Result: 2.5", output)

    def test_quit_exits_cleanly(self):
        output = self._capture_repl(["quit"])
        self.assertIn("Goodbye!", output)

    def test_exit_exits_cleanly(self):
        output = self._capture_repl(["exit"])
        self.assertIn("Goodbye!", output)

    def test_division_by_zero_prints_error(self):
        output = self._capture_repl(["10 / 0", "quit"])
        self.assertIn("Error:", output)
        self.assertIn("zero", output.lower())

    def test_bad_format_prints_input_error(self):
        output = self._capture_repl(["bad input here extra tokens", "quit"])
        self.assertIn("Input error:", output)

    def test_non_numeric_token_prints_input_error(self):
        output = self._capture_repl(["abc + 4", "quit"])
        self.assertIn("Input error:", output)

    def test_repl_continues_after_bad_input(self):
        # After a bad expression the REPL should continue and process a valid one.
        output = self._capture_repl(["not valid", "2 + 2", "quit"])
        self.assertIn("Input error:", output)
        self.assertIn("Result: 4", output)

    def test_startup_banner_is_printed(self):
        output = self._capture_repl(["quit"])
        self.assertIn("Simple Calculator", output)


if __name__ == "__main__":
    unittest.main()
