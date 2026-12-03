"""Evaluation of postfix constant expressions."""
from dataclasses import dataclass

from confgen.errors import ConfigError


@dataclass(frozen=True)
class Op:
    """Operation token of a postfix expression."""

    name: str


def _is_number(value):
    """Return True if value is an integer number."""
    return isinstance(value, int) and not isinstance(value, bool)


def _pop(stack, op_name):
    """Pop an operand from the stack or raise ConfigError."""
    if not stack:
        raise ConfigError(f"{op_name}: not enough operands")
    return stack.pop()


def _pop_number(stack, op_name):
    """Pop an operand that must be a number."""
    value = _pop(stack, op_name)
    if not _is_number(value):
        raise ConfigError(f"{op_name}: number expected")
    return value


def apply_plus(stack):
    """Apply addition to two topmost numbers."""
    right = _pop_number(stack, "+")
    left = _pop_number(stack, "+")
    stack.append(left + right)


def apply_mod(stack):
    """Apply remainder of division to two topmost numbers."""
    divisor = _pop_number(stack, "mod()")
    dividend = _pop_number(stack, "mod()")
    if not divisor:
        raise ConfigError("mod(): division by zero")
    stack.append(dividend % divisor)


def apply_sort(stack):
    """Sort the topmost array of numbers in ascending order."""
    array = _pop(stack, "sort()")
    if not isinstance(array, list):
        raise ConfigError("sort(): array expected")
    if not all(_is_number(item) for item in array):
        raise ConfigError("sort(): array of numbers expected")
    stack.append(sorted(array))


OPERATIONS = {"+": apply_plus, "mod()": apply_mod, "sort()": apply_sort}


def evaluate(items):
    """Evaluate a postfix expression given as a list of items."""
    stack = []
    for item in items:
        if isinstance(item, Op):
            OPERATIONS[item.name](stack)
        else:
            stack.append(item)
    if not stack or stack[1:]:
        raise ConfigError("expression must produce exactly one value")
    return stack[0]
