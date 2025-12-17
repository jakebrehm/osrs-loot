"""
Contains core code related to drop sources, such as protocols.
"""

from typing import Protocol

from ..loot.loot import LootItem


class Source(Protocol):
    """A protocol for custom classes that represent a drop source."""

    # TODO: Determine way to store data such as display name

    def simulate(self) -> list[LootItem]:
        """Simulates a roll on the source's drop table."""
        ...
