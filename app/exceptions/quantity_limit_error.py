"""Custom exception for quantity limit violations."""


class QuantityLimitError(Exception):
    """Raised when a requested quantity exceeds available stock or the per-order limit of 3."""

    def __init__(self, message: str = "Quantity exceeds allowed limit.") -> None:
        """Initialize the error with a clear user-facing message."""
        super().__init__(message)
        self.message = message