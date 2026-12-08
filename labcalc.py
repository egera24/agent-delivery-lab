"""Tiny fixture module for the delivery lab.

This file exists only to give the CI check something deterministic to run.
It is not production code and must not be imported by the platform.
"""


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


def subtract(a: int, b: int) -> int:
    """Return the difference of two integers (a - b)."""
    return a - b


def is_even(n: int) -> bool:
    """Return True when n is even."""
    return n % 2 == 0
