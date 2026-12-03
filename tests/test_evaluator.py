"""Tests of the postfix expression evaluator."""
import unittest

from confgen.errors import ConfigError
from confgen.evaluator import Op, evaluate


class EvaluatorTests(unittest.TestCase):
    """Direct tests of evaluate()."""

    def test_plus(self):
        """Addition of two numbers."""
        self.assertEqual(evaluate([1, 2, Op("+")]), 3)

    def test_mod(self):
        """Remainder of division."""
        self.assertEqual(evaluate([7, 4, Op("mod()")]), 3)

    def test_sort(self):
        """Sorting an array."""
        self.assertEqual(evaluate([[2, 1], Op("sort()")]), [1, 2])

    def test_not_enough_operands(self):
        """Operator without operands."""
        with self.assertRaises(ConfigError):
            evaluate([1, Op("+")])

    def test_leftover_values(self):
        """Expression leaving two values."""
        with self.assertRaises(ConfigError):
            evaluate([1, 2])

    def test_sort_not_array(self):
        """sort() applied to a number."""
        with self.assertRaises(ConfigError):
            evaluate([1, Op("sort()")])

    def test_sort_nested(self):
        """sort() applied to an array with nested arrays."""
        with self.assertRaises(ConfigError):
            evaluate([[[1], 2], Op("sort()")])

    def test_plus_array(self):
        """Addition applied to an array."""
        with self.assertRaises(ConfigError):
            evaluate([[1], 2, Op("+")])
