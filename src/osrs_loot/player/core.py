"""
Contains code related to the player.
"""

from dataclasses import dataclass, field
from typing import Any

from osrs_loot.sources.core import Source


@dataclass
class Player:
    """Represents a player in Old School RuneScape."""

    killcounts: dict[Source, int] = field(default_factory=dict, repr=False)
    collection_log: dict[int, int] = field(default_factory=dict, repr=False)

    # Separate dictionary for source-specific data
    data: dict[Any, Any] = field(default_factory=dict, repr=False)
