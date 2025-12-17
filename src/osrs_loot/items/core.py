"""
Contains core code relating to items.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    """Represents a single item in Old School RuneScape."""

    id: int
    name: str
