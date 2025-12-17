"""
Contains core code related to drops, such as protocols.
"""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Quantity(Protocol):
    """Represents a quantity of an item."""

    def resolve(self) -> int:
        """Resolves the quantity and returns a single integer."""
        ...
