"""
Contains all code related to loot.

Loot is intended to be the actual drops from a simulation, as opposed to
the theoretical drops from a drop table.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LootItem:
    """"""  # TODO: Docstring

    item_id: int
    quantity: int = 1


class Loot:
    """Loot from the simulation of a drop source."""

    def __init__(self, drops: list[LootItem] | None = None) -> None:
        """"""  # TODO: Docstring
        self.drops = drops if drops is not None else []

    def add(self, drop: LootItem) -> None:
        """"""  # TODO: Docstring
        self.drops.append(drop)

    def add_all(self, drops: list[LootItem]) -> None:
        """"""  # TODO: Docstring
        self.drops.extend(drops)

    def get(self) -> list[LootItem]:
        """Gets the full, expanded list of stored drops."""
        return self.drops

    def collect(self) -> dict[int, int]:
        """Gets a condenses list of unique drops and their quantities."""
        result: dict[int, int] = {}
        ...  # TODO: Implement
        for drop in self.drops:
            result[drop.item_id] = result.get(drop.item_id, 0) + drop.quantity
        return result

    def __repr__(self) -> str:
        """"""  # TODO: Docstring
        return f"Loot({self.drops})"  # TODO: Update
