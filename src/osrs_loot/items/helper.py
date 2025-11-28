"""
Contains helper functions for item data.
"""

import re
from collections.abc import Collection
from typing import Final

import requests
from bs4 import BeautifulSoup

from ..core.item import Item

# MARK: Constants


ITEM_IDS_WIKI_URL = "https://oldschool.runescape.wiki/w/Item_IDs"
ITEM_NAME_PATTERN: Final[str] = (
    r"^(?P<name>.+?)(?:\s\((?P<modifier>.*)\))?"
    r"(?:\#(?P<option>.*))?$"
)


# MARK: Functions


def fetch_items_from_wiki(user_agent: str | None) -> Collection[Item]:
    """Fetches item data from the Old School RuneScape Wiki.

    If no user agent is provided, the ITEM_IDS_WIKI_USER_AGENT constant will be
    used.
    """

    # Make the request
    headers = {}
    if user_agent is not None:
        headers["User-Agent"] = user_agent
    response = requests.get(ITEM_IDS_WIKI_URL, headers=headers)
    response.raise_for_status()

    # Parse the HTML content and find the table on the page
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")
    if table is None:
        raise ValueError("No table found on the page.")

    # Decode the table data into Item objects
    items: list[Item] = []
    for row in table.find_all("tr")[1:]:
        cells = row.find_all("td")
        if len(cells) == 2:
            item = Item(
                id=cells[1].get_text(strip=True),
                name=cells[0].get_text(strip=True),
            )
            items.append(item)
        else:
            raise ValueError("Unexpected number of cells found in table row.")
    return items


def parse_item_name(name: str) -> str:
    """Parses the base name of an item from its name."""
    matched = re.match(ITEM_NAME_PATTERN, name)
    if matched is None:
        raise ValueError(f"Could not parse item name: {name}")
    return matched.group("name")
