"""
Contains the registry for storing drop sources.
"""

from .core import Source
from .vardorvis import Vardorvis


class SourceRegistry[K, V]:
    """Generic implementation of the registry pattern."""

    def __init__(self) -> None:
        """Initialize the registry with an empty internal dictionary."""
        self._store: dict[K, V] = {}

    def register(self, key: K, value: V) -> None:
        """Store a key-value pair in the registry."""
        if key in self._store:
            raise KeyError(f"Key {key!r} already registered")
        self._store[key] = value

    def unregister(self, key: K) -> None:
        """Remove a key-value pair from the registry."""
        if key not in self._store:
            raise KeyError(f"Key {key!r} not found")
        del self._store[key]

    def get(self, key: K) -> V:
        """Gets a value by its key."""
        if value := self._store.get(key):
            return value
        else:
            raise KeyError(f"Key {key!r} not found")

    def keys(self) -> list[K]:
        """Gets a lists of all currently registered keys."""
        return list(self._store.keys())

    def __contains__(self, key: K) -> bool:
        """Checks if a key is currently in the registry."""
        return key in self._store


def get_registry() -> SourceRegistry[str, type[Source]]:
    """Creates and sets up the registry."""
    registry: SourceRegistry[str, type[Source]] = SourceRegistry()

    # Register drop sources
    registry.register(Vardorvis.DISPLAY_NAME, Vardorvis)

    return registry
