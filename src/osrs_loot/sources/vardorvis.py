"""
Code related to the Vardorvis drop source.
"""

import math
from enum import Enum, auto

from ..drops.drops import Drop, DropGroup
from ..drops.tables import DropTable
from ..loot.loot import LootItem
from ..player.core import Player
from ..utilities.math import is_successful, random_decision, weighted_decision
from .core import Source


class VardorvisData(Enum):
    """Keys to use for source-specific player data."""

    HAS_TABLET = "has_strangled_tablet"
    VESTIGE_PROGRESS = "ultor_vestige_progress"


class PrimaryUniqueOptions(Enum):
    """Options that can be rolled on the primary uniques table."""

    VIRTUS_PIECE = auto()
    RING_PROGRESS = auto()
    CHROMIUM_INGOT = auto()
    AXE_PIECE = auto()


# Create a list of things that can be rolled on the primary uniques table
# This does not use a DropTable because it does not weigh items directly
PRIMARY_UNIQUES: list[tuple[PrimaryUniqueOptions, float]] = [
    (PrimaryUniqueOptions.VIRTUS_PIECE, 1 / 8),
    (PrimaryUniqueOptions.RING_PROGRESS, 3 / 8),
    (PrimaryUniqueOptions.CHROMIUM_INGOT, 3 / 8),
    (PrimaryUniqueOptions.AXE_PIECE, 1 / 8),
]

# Create the supplies drop group
SUPPLIES_TABLE = DropTable("supplies")
SUPPLIES_TABLE.add(
    DropGroup(
        Drop(7060, quantity=(3, 4)),  # Tuna potato
        Drop(139, quantity=1),  # Prayer potion(3)
        Drop(12699, quantity=1),  # Super combat potion(2)
    )
)

# Create the standard table
STANDARD_TABLE = DropTable("standard")
STANDARD_TABLE.add(Drop(453, 130), rate=1 / 12.5)  # Coal
STANDARD_TABLE.add(Drop(449, 45), rate=1 / 12.5)  # Adamantite ore
STANDARD_TABLE.add(Drop(19580, 36), rate=1 / 12.5)  # Rune javelin tips
STANDARD_TABLE.add(Drop(19582, 36), rate=1 / 12.5)  # Dragon javelin tips
STANDARD_TABLE.add(Drop(1619, 25), rate=1 / 20)  # Uncut ruby
STANDARD_TABLE.add(Drop(1617, 25), rate=1 / 20)  # Uncut diamond
STANDARD_TABLE.add(Drop(451, 18), rate=1 / 50)  # Runite ore
STANDARD_TABLE.add(Drop(11232, 100), rate=1 / 50)  # Dragon dart tip
STANDARD_TABLE.add(Drop(7936, 120), rate=1 / 100)  # Pure essence
STANDARD_TABLE.add(Drop(440, 38), rate=1 / 100)  # Iron ore
STANDARD_TABLE.add(Drop(442, 38), rate=1 / 100)  # Silver ore
STANDARD_TABLE.add(Drop(447, 38), rate=1 / 100)  # Mithril ore
STANDARD_TABLE.add(Drop(1607, 17), rate=1 / 100)  # Sapphire
STANDARD_TABLE.add(Drop(1605, 17), rate=1 / 100)  # Emerald
STANDARD_TABLE.add(Drop(1603, 17), rate=1 / 100)  # Ruby
STANDARD_TABLE.add(Drop(383, 200), rate=1 / 100)  # Raw shark
STANDARD_TABLE.add(Drop(4699, 200), rate=1 / 12.5)  # Lava rune
STANDARD_TABLE.add(Drop(565, 200), rate=1 / 12.5)  # Blood rune
STANDARD_TABLE.add(Drop(566, 400), rate=1 / 50)  # Soul rune
STANDARD_TABLE.add(Drop(825, 42), rate=1 / 100)  # Bronze javelin
STANDARD_TABLE.add(Drop(828, 42), rate=1 / 100)  # Mithril javelin
STANDARD_TABLE.add(Drop(829, 42), rate=1 / 100)  # Adamant javelin
STANDARD_TABLE.add(Drop(9245, 60), rate=1 / 100)  # Onyx bolts (e)
STANDARD_TABLE.add(Drop(558, 120), rate=1 / 100)  # Mind rune
STANDARD_TABLE.add(Drop(554, 120), rate=1 / 100)  # Fire rune
# STANDARD_TABLE.raise_for_rates()  # TODO: Standard loot does not add to 1?


class Vardorvis(Source):
    """Represents the Vardorvis drop source."""

    display_name: str = "Vardorvis"  # TODO: Implement in protocol

    def __init__(
        self,
        player: Player,
        awakened: bool = False,
        perfect_kill: bool = False,
    ) -> None:
        """Initializes the Vardorvis object."""
        self.player = player
        self.awakened = awakened
        self.perfect_kill = perfect_kill

        # Initialize instance variables
        # TODO: Move tablet check to CollectionLog when implement
        self.player.data[VardorvisData.HAS_TABLET] = False
        self.player.data[VardorvisData.VESTIGE_PROGRESS] = 0

    def simulate(self) -> list[LootItem]:
        """Simulates a roll on the drop table."""
        drops: list[LootItem] = []
        if is_successful((1 if not self.awakened else 3) / 136):
            # Roll the primary uniques table
            primary_loot = self._roll_primary_uniques()
            drops.extend(primary_loot)
        else:
            # Roll the secondary uniques table
            secondary_loot = self._roll_secondary_uniques()
            drops.extend(secondary_loot)
            # Roll the standard loot tables
            if not secondary_loot:
                if is_successful(1 / 5):
                    supples_loot = self._roll_supplies_loot()
                    drops.extend(supples_loot)
                else:
                    standard_loot = self._roll_standard_loot()
                    drops.extend(standard_loot)
        # Always roll the tertiary table
        drops.extend(self._roll_tertiary_loot())
        return drops

    def _roll_primary_uniques(self) -> list[LootItem]:
        """Rolls the primary uniques table."""  # TODO: Docstring
        result: list[LootItem] = []
        match weighted_decision(*PRIMARY_UNIQUES)[0]:
            case PrimaryUniqueOptions.VIRTUS_PIECE:
                # Random Virtus robe piece
                result.append(LootItem(random_decision(26241, 26243, 26245)))
            case PrimaryUniqueOptions.RING_PROGRESS:
                self.player.data[VardorvisData.VESTIGE_PROGRESS] += 1
                if self.player.data[VardorvisData.VESTIGE_PROGRESS] == 3:
                    # Drop Ultor vestige and reset progress
                    result.append(LootItem(28285))
                    self.player.data[VardorvisData.VESTIGE_PROGRESS] = 0
            case PrimaryUniqueOptions.CHROMIUM_INGOT:
                result.append(LootItem(28276))  # Chromium ingot
            case PrimaryUniqueOptions.AXE_PIECE:
                result.append(LootItem(28319))  # Executioner's axe head
        return result

    def _roll_secondary_uniques(self) -> list[LootItem]:
        """Rolls the secondary uniques table."""
        result: list[LootItem] = []
        # TODO: Move strangled tablet check to collection log
        has_strangled_tablet = self.player.data[VardorvisData.HAS_TABLET]
        if is_successful(1 / 80):
            result.append(LootItem(28334))  # Awakener's orb
        elif not has_strangled_tablet and is_successful(1 / 25):
            result.append(LootItem(28330))  # Strangled tablet
            self.player.data[VardorvisData.HAS_TABLET] = True
        elif is_successful(1 / 200):  # TODO: Rate should be dynamic
            result.append(LootItem(28268))  # Blood quartz
        return result

    def _roll_supplies_loot(self) -> list[LootItem]:
        """Rolls the supplies loot table."""
        result: list[LootItem] = []
        for drop in SUPPLIES_TABLE.roll():
            result.extend(drop.resolve())
        return result

    def _roll_standard_loot(self) -> list[LootItem]:
        """Rolls the standard loot table."""
        result: list[LootItem] = []
        for drops in STANDARD_TABLE.roll():
            for d, drop in enumerate(drops.resolve()):
                if self.perfect_kill:
                    drop.quantity = math.floor(1.5 * drop.quantity)
                result.append(drop)
        return result

    def _roll_tertiary_loot(self) -> list[LootItem]:
        """Rolls the tertiary loot table."""
        result: list[LootItem] = []
        # TODO: Revisit implementation once player class is implemented
        if is_successful(1 / 3000):
            result.append(LootItem(28248))  # Butch pet
        # TODO: Check for clue scroll eligibility and slayer task
        return result
