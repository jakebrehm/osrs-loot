"""
Contains all code related to loot.

Loot is intended to be the actual drops from a simulation, as opposed to
the theoretical drops from a drop table.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LootItem:
    """Simple structure containing information about a drop/loot."""

    item_id: int
    quantity: int = 1


class Loot:
    """Loot from the simulation of a drop source."""

    def __init__(self, drops: list[LootItem] | None = None) -> None:
        """Initializes the Loot instance."""
        self.drops = drops if drops is not None else []

    def add(self, drop: LootItem) -> None:
        """Adds a single loot item to the internal loot collection."""
        self.drops.append(drop)

    def add_all(self, drops: list[LootItem]) -> None:
        """Adds a list of loot items to the internal loot collection."""
        self.drops.extend(drops)

    def get(self) -> list[LootItem]:
        """Gets the full, expanded list of stored drops."""
        return self.drops

    def collect(self) -> dict[int, int]:
        """Gets a condenses list of unique drops and their quantities."""
        result: dict[int, int] = {}
        for drop in self.drops:
            result[drop.item_id] = result.get(drop.item_id, 0) + drop.quantity
        return result

    def __contains__(self, value: int) -> bool:
        """Determines if the specified value is in the stored loot."""
        return value in [i.item_id for i in self.drops]

    def __repr__(self) -> str:
        """Returns a string representation of the instance."""
        return f"Loot({self.drops})"
