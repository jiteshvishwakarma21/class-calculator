"""Class calculator module.

Students add calculator operations to this file through Pull Requests.
"""

Number = int | float


def add(a: Number, b: Number) -> Number:
    """Return the sum of a and b.

    >>> add(2, 3)
    5
    """
    return a + b


def subtract(a: Number, b: Number) -> Number:
    """Return the difference a - b.

    >>> subtract(5, 3)
    2
    """
    return a - b


def multiply(a: Number, b: Number) -> Number:
    """Return the product of a and b.

    >>> multiply(3, 4)
    12
    """
    return a * b
