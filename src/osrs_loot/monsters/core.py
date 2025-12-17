"""
Contains core code related to monsters, such as protocols.
"""

from typing import Protocol

from ..loot.loot import LootItem


class Monster(Protocol):
    """A protocol for custom classes that represent a monster."""

    def simulate(self) -> list[LootItem]:
        """Simulates a roll on the monster's drop table."""
        ...
