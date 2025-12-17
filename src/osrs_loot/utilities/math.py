"""
Contains math-related utility functions.
"""

import random


def is_successful(probability: float) -> bool:
    """Determines if a roll is successful."""
    return random.random() < probability


def random_decision[T](*args: T) -> T:
    """Randomly selects an item from a list of items."""
    return random.choice(args)


def weighted_decision[T](*args: tuple[T, float], k: int = 1) -> list[T]:
    """Takes any number of item-weight tuples and makes a weighted decision.

    The only keyword argument, `k`, is the number of decisions to make, which
    defaults to 1.
    """
    population, weights = list(zip(*args))
    return random.choices(population=population, weights=weights, k=k)
