"""
Contains core code related to drop sources, such as protocols.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Protocol

from ..loot.loot import LootItem

if TYPE_CHECKING:
    from ..player.core import Player


class Source(Protocol):
    """A protocol for custom classes that represent a drop source."""

    DISPLAY_NAME: str

    def __init__(self, player: Player, *args, **kwargs) -> None:
        """Initializes the drop source."""
        ...

    def simulate(self) -> list[LootItem]:
        """Simulates a roll on the source's drop table."""
        ...
