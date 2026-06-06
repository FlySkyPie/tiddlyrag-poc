"""
Search tests — confirm the store can find tiddlers.
"""

from unittest.mock import MagicMock
from typing import Any
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...bag.entity import BagEntity
from ...tiddler.entity import TiddlerEntity
from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper

from .test_muchdata import _muchdata

name = "boom\u00BB\u00BBboom"


@pytest.fixture(scope="module")
def search_env():
    """Set up the module-level environment with store and muchdata."""
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)

    _muchdata(store)

    yield {
        "store": store,
        "store_helper": store_helper,
    }


def test_simple_search(search_env: dict[str, Any]) -> None:
    """Search for a tiddler by text content, return a collection."""
    store: StoreFacade = search_env["store"]

    tiddlers = list(store.search("i am tiddler 0"))

    assert len(tiddlers) > 0
    assert type(tiddlers[0]) == TiddlerEntity
    assert tiddlers[0].text == ""


def test_unicode_search(search_env: dict[str, Any]) -> None:
    """Search for a tiddler whose text contains unicode characters."""
    store: StoreFacade = search_env["store"]

    bag = BagEntity(name)
    store.put(bag)

    tiddler = TiddlerEntity("barney", name)
    tiddler.text = name

    store.put(tiddler)

    tiddlers = list(store.search(name))

    assert len(tiddlers) == 1
