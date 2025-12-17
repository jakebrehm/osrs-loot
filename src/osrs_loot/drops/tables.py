"""
Contains code related to drop tables for a drop source.
"""

from collections import namedtuple

from ..utilities.math import weighted_decision
from .drops import AnyDrop

TableItem = namedtuple("TableItem", ["drop", "rate"])


class DropTable:
    """Represents a drop source's drop table.

    The intention of the loot table is to allow for easy organization and
    resolvability of drops. It is by no means required to implement a drop
    source, since sources can handle their drops in any way desired.
    """

    def __init__(self, name: str) -> None:
        """Initializes the DropTable object."""
        self.name: str = name
        self.table: list[TableItem] = []

    def add(self, drop: AnyDrop, rate: float = 1) -> None:
        """Adds a drop group to the table."""
        self.table.append(TableItem(drop, rate))

    def roll(self) -> list[AnyDrop]:
        """"""  # TODO: Docstring
        return weighted_decision(*self.table)

    def raise_for_rates(self, tolerance: float = 1e-9) -> None:
        """Checks that the rates of the stored drops add to 1."""
        if abs(self.total_rate - 1) > tolerance:
            message = (
                f"Rates should sum to 1 for table {self.name}, but instead sum "
                f"to {self.total_rate}"
            )
            raise ValueError(message)

    @property
    def total_rate(self) -> float:
        """The total drop rate of all drops in the table."""
        return sum(item.rate for item in self.table)
