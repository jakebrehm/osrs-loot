"""
Contains code for a database-backed item data service.
"""

from collections.abc import Collection
from typing import Self

from sqlalchemy import Column, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from ..core.item import Item
from .protocols import ItemDataService

Base = declarative_base()


class ItemModel(Base):
    """A model for an item in Old School RuneScape."""

    __tablename__ = "items"
    id = Column(String, primary_key=True)
    name = Column(String, primary_key=True, index=True)

    def to_item(self) -> Item:
        """"""  # TODO: Docstring
        return Item(id=str(self.id), name=str(self.name))

    @classmethod
    def from_item(cls, item: Item) -> Self:
        """"""  # TODO: Docstring
        return cls(id=item.id, name=item.name)


class DatabaseItemDataService(ItemDataService):
    """A service for storing and retrieving item data using a database."""

    def __init__(self, url: str = "sqlite:///osrs_loot.db") -> None:
        """Initializes the object."""
        self.engine = create_engine(url)
        Base.metadata.create_all(self.engine)
        self.session = sessionmaker(bind=self.engine)()

    def save(self, items: Collection[Item]) -> None:
        """Saves item data to the source."""
        items = [ItemModel.from_item(item) for item in items]
        self.session.query(ItemModel).delete()
        self.session.add_all(items)
        self.session.commit()

    def load(self) -> Collection[Item]:
        """Loads item data from the source."""
        items = self.session.query(ItemModel).all()
        return [item.to_item() for item in items]

    def get_by_id(self, id: str | int) -> Collection[Item]:
        """Gets all items with the given ID."""
        if isinstance(id, int):
            id = str(id)
        items = self.session.query(ItemModel).filter_by(id=id).all()
        if items is None:
            raise ValueError(f"Item with ID {id} not found.")
        return [item.to_item() for item in items]

    def get_by_name(self, name: str) -> Collection[Item]:
        """Gets all items with the given name."""
        items = self.session.query(ItemModel).filter_by(name=name).all()
        if items is None:
            raise ValueError(f"Item with name {name} not found.")
        return [item.to_item() for item in items]
