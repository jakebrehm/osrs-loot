"""
Contains code related to drops from a drop source.
"""

from __future__ import annotations

from typing import Protocol

from ..loot.loot import LootItem
from .quantity import AnyQuantity, convert_quantity


class AnyDrop(Protocol):  # TODO: Move to core
    """"""  # TODO: Docstring

    def resolve(self) -> list[LootItem]:
        """"""  # TODO: Docstring
        ...


class Drop:
    """A drop from a drop source, comprised of one or more Item objects."""

    def __init__(
        self,
        item_id: int,
        quantity: AnyQuantity = 1,
    ) -> None:
        """Initalizes the Drop object."""
        self.item_id = item_id
        self.quantity = convert_quantity(quantity)

    def resolve(self) -> list[LootItem]:
        """"""  # TODO: Docstring
        return [LootItem(self.item_id, self.quantity.resolve())]

    def __repr__(self) -> str:
        return f"Drop({self.item_id}, {self.quantity})"  # TODO: Update


class DropGroup:
    """Represents a collection of multiple Drop objects."""

    def __init__(self, *drops: Drop, quantity: AnyQuantity = 1) -> None:
        """Initializes the DropGroup object."""
        self.drops = drops
        self.quantity = convert_quantity(quantity)

    def resolve(self) -> list[LootItem]:
        """"""  # TODO: Docstring
        result: list[LootItem] = []
        for drop in self.drops:
            result.extend(drop.resolve())
        return result

    def __repr__(self) -> str:
        return f"DropGroup({self.drops}, {self.quantity})"  # TODO: Update
