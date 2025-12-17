"""
Contains code related to drop quantities.
"""

import random

from .core import Quantity

type QuantityLike = int | tuple[int, ...] | list[int]
type AnyQuantity = Quantity | QuantityLike


def convert_quantity(value: AnyQuantity) -> Quantity:
    """"""  # TODO: Docstring
    if isinstance(value, Quantity):
        return value
    elif isinstance(value, int):
        return SimpleQuantity(value)
    elif isinstance(value, tuple) or isinstance(value, list):
        if all(isinstance(item, int) for item in value):
            return RandomQuantity(*value)
    raise ValueError("Could not convert quantity")  # TODO: Improve error


class SimpleQuantity(Quantity):
    """Represents a basic, straightforward quantity of an item."""

    def __init__(self, quantity: int) -> None:
        """Initializes the SimpleQuantity object."""
        self.quantity = quantity

    def resolve(self) -> int:
        """Resolves the quantity and returns a single integer."""
        return self.quantity

    def __repr__(self) -> str:
        return f"SimpleQuantity({self.quantity})"


class RandomQuantity(Quantity):
    """Represents a quantity of an item that randomly selects from a range."""

    def __init__(self, minimum: int, maximum: int, step: int = 1) -> None:
        """Initializes the RangeQuantity object."""
        self.minimum = minimum
        self.maximum = maximum
        self.step = step

    def resolve(self) -> int:
        """Resolves the quantity and returns a single integer."""
        return random.randrange(self.minimum, self.maximum + 1, self.step)

    def __repr__(self) -> str:
        return f"RandomQuantity({self.minimum}, {self.maximum}, {self.step})"
