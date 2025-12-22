"""
Contains core functionality related to simulations.
"""

from dataclasses import dataclass
from typing import Self

from ..loot.loot import Loot
from ..player.core import Player
from ..sources.core import Source


@dataclass
class SimulatorState:
    """Simple structure containing the current state of the simulator."""

    rolls: int
    loot: Loot


class Simulator:
    """Handler for simulating rolls of a drop source."""

    def __init__(self, player: Player, source: Source) -> None:
        """Initializes the simulator."""
        self.player: Player = player
        self.source: Source = source
        self.reset()

    @property
    def loot(self) -> Loot:
        """Gets the current loot of the simulation."""
        return self._loot

    def reset(self) -> None:
        """Resets the instance to its current state."""
        self._loot = Loot()
        self.rolls = 0

    def grind_until(self, target_rolls: int) -> SimulatorState:
        """Simulates the sources until the specified number of rolls."""
        while self.rolls < target_rolls:
            self.rolls += 1
            drop = self.source.simulate()
            self._loot.add_all(drop)
        return SimulatorState(self.rolls, self._loot)

    def grind_for_item(self, target_item_id: int) -> SimulatorState:
        """Simulates until the specified target item ID has dropped."""
        dropped_item_ids: set[int] = set()
        while target_item_id not in dropped_item_ids:
            self.rolls += 1
            drop = self.source.simulate()
            self._loot.add_all(drop)
            dropped_item_ids.update({item.item_id for item in drop})
        return SimulatorState(self.rolls, self._loot)

    def grind_for_items(
        self,
        target_item_ids: list[int] | set[int],
    ) -> SimulatorState:
        """Simulates until all target item IDs have been dropped."""
        dropped_item_ids: set[int] = set()
        while not set(target_item_ids).issubset(dropped_item_ids):
            self.rolls += 1
            drop = self.source.simulate()
            self._loot.add_all(drop)
            dropped_item_ids.update({item.item_id for item in drop})
        return SimulatorState(self.rolls, self._loot)

    def __iter__(self) -> Self:
        """Returns an iterator for the object."""
        return self

    def __next__(self) -> Self:
        """Returns the next item from the iterator."""
        self.rolls += 1
        return self
