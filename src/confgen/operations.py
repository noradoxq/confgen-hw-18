"""Operations available in constant expressions."""

from confgen.errors import ConfigError


def _require_int(value, name):
    """Return ``value`` if it is a number, otherwise raise ConfigError."""
    if not isinstance(value, int):
        raise ConfigError(f"{name}: number expected")
    return value


def op_add(left, right):
    """Add two numbers or concatenate two arrays."""
    both_lists = isinstance(left, list) and isinstance(right, list)
    if both_lists:
        return left + right
    return _require_int(left, "+") + _require_int(right, "+")


def op_mod(left, right):
    """Return the remainder of dividing ``left`` by ``right``."""
    divisor = _require_int(right, "mod")
    if not divisor:
        raise ConfigError("mod: division by zero")
    return _require_int(left, "mod") % divisor


def op_sort(items):
    """Return a sorted copy of an array of numbers."""
    if not isinstance(items, list):
        raise ConfigError("sort: array expected")
    for item in items:
        _require_int(item, "sort")
    return sorted(items)


BINARY = {"+": op_add, "mod": op_mod}
UNARY = {"sort": op_sort}