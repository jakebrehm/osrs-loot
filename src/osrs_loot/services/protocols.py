"""
Contains protocols for objects such as data services.
"""

from collections.abc import Collection
from typing import Protocol

from ..core.item import Item


class ItemDataService(Protocol):
    """A service for retrieving item data."""

    def save(self, items: Collection[Item]) -> None:
        """Saves item data to the source."""
        ...

    def load(self) -> Collection[Item]:
        """Loads item data from the source."""
        ...

    def get_by_id(self, id: str) -> Collection[Item]:
        """Gets an item by its ID."""
        ...

    def get_by_name(self, name: str) -> Collection[Item]:
        """Gets an item by its name."""
        ...
