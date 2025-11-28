"""
Contains code for a database-backed item data service.
"""

import json
from collections.abc import Collection
from pathlib import Path

from ..core.item import Item
from .protocols import ItemDataService


class JsonItemDataService(ItemDataService):
    """A service for storing and retrieving item data using a JSON file."""

    def __init__(self, path: Path | str) -> None:
        """Initializes the object."""
        self.path = path

    def save(self, items: Collection[Item]) -> None:
        """Saves item data to the source."""
        serializable_items = [(item.id, item.name) for item in items]
        with open(self.path, "w") as f:
            f.write(json.dumps(serializable_items))

    def load(self) -> Collection[Item]:
        """Loads item data from the source."""
        with open(self.path, "r") as f:
            result = json.loads(f.read())
        return [Item(id=id, name=name) for id, name in result]

    def get_by_id(self, id: str | int) -> Collection[Item]:
        """Gets all items with the given ID."""
        if isinstance(id, int):
            id = str(id)
        return [item for item in self.load() if item.id == id]

    def get_by_name(self, name: str) -> Collection[Item]:
        """Gets all items with the given name."""
        return [item for item in self.load() if item.name == name]
