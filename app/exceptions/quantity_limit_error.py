"""Custom exception for quantity limit violations."""


class QuantityLimitError(Exception):
    """Raised when requested quantity exceeds stock or per-order limit of 3 units."""

    pass
