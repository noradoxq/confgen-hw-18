"""Tests of the parser: every language construct."""
import unittest

from confgen.errors import ConfigError
from confgen.parser import parse_text


class ValueTests(unittest.TestCase):
    """Numbers, arrays and declarations."""

    def test_number(self):
        """A plain number."""
        self.assertEqual(parse_text("a := 5;"), {"a": 5})

    def test_signed_numbers(self):
        """Numbers with explicit signs."""
        result = parse_text("a := -5; b := +7;")
        self.assertEqual(result, {"a": -5, "b": 7})

    def test_array(self):
        """An array of numbers."""
        self.assertEqual(parse_text("a := << 1, 2, 3 >>;"), {"a": [1, 2, 3]})

    def test_empty_array(self):
        """An empty array."""
        self.assertEqual(parse_text("a := << >>;"), {"a": []})

    def test_nested_array(self):
        """Arrays inside arrays."""
        result = parse_text("a := << << 1 >>, << 2, 3 >> >>;")
        self.assertEqual(result, {"a": [[1], [2, 3]]})

    def test_empty_program(self):
        """A program without declarations."""
        self.assertEqual(parse_text(""), {})


class CommentTests(unittest.TestCase):
    """Single-line and multi-line comments."""

    def test_line_comment(self):
        """Line comment starting with C."""
        result = parse_text("C comment text\na := 1;")
        self.assertEqual(result, {"a": 1})

    def test_empty_line_comment(self):
        """Line comment consisting only of C."""
        self.assertEqual(parse_text("C\na := 1;"), {"a": 1})

    def test_block_comment(self):
        """Multi-line comment."""
        result = parse_text("{-\nmany\nlines\n-}\na := 1;")
        self.assertEqual(result, {"a": 1})

    def test_constant_named_c(self):
        """A constant named C is not a comment."""
        self.assertEqual(parse_text("C := 3;"), {"C": 3})


class EvaluationTests(unittest.TestCase):
    """Constant expressions inside the language."""

    def test_reference(self):
        """Reference to a constant."""
        result = parse_text("a := 2; b := ^[a];")
        self.assertEqual(result["b"], 2)

    def test_plus(self):
        """Addition with a constant."""
        result = parse_text("a := 2; b := ^[a 1 +];")
        self.assertEqual(result["b"], 3)

    def test_mod(self):
        """Remainder of division."""
        self.assertEqual(parse_text("a := ^[17 5 mod()];"), {"a": 2})

    def test_sort(self):
        """Sorting of an array constant."""
        result = parse_text("a := << 3, 1, 2 >>; b := ^[a sort()];")
        self.assertEqual(result["b"], [1, 2, 3])

    def test_nested_in_array(self):
        """Expression used as an array element."""
        result = parse_text("a := 1; b := << ^[a 1 +], 5 >>;")
        self.assertEqual(result["b"], [2, 5])

    def test_array_literal_in_expression(self):
        """Array literal inside an expression."""
        result = parse_text("a := ^[<< 2, 1 >> sort()];")
        self.assertEqual(result["a"], [1, 2])


class ErrorTests(unittest.TestCase):
    """Syntax and evaluation errors."""

    def test_missing_semicolon(self):
        """Declaration without a semicolon."""
        with self.assertRaises(ConfigError):
            parse_text("a := 1")

    def test_bad_character(self):
        """Unknown character."""
        with self.assertRaises(ConfigError):
            parse_text("a := @;")

    def test_undefined_constant(self):
        """Reference to an unknown constant."""
        with self.assertRaises(ConfigError):
            parse_text("a := ^[x];")

    def test_division_by_zero(self):
        """mod() with zero divisor."""
        with self.assertRaises(ConfigError):
            parse_text("a := ^[1 0 mod()];")
