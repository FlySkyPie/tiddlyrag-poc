"""
Test that things work correctly when attempting to filter
the contents of a bag.
"""

from unittest.mock import MagicMock
from typing import Any
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.filters.select import SelectFilter
from tiddlymicroweb.domain.filters.sort import SortFilter
from tiddlymicroweb.domain.filters.facade import FilterFacade

from ..bag.entity import BagEntity
from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper

from .resolver import OverlayResolver


@pytest.fixture(scope="module")
def test_env():
    """Sets up the module-level environment and store, and ensures cleanup after tests."""
    environ: Any = {"tiddlyweb.config": {}}

    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)

    select_filter = SelectFilter(store)
    sort_filter = SortFilter(store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    resolver = OverlayResolver(filter_facade)

    environ["tiddlyweb.store"] = store

    yield {
        "environ": environ,
        "store": store,
        "filter_facade": filter_facade,
        "resolver": resolver,
    }


@pytest.fixture(scope="module")
def tiddlers():
    TiddlerOne = TiddlerEntity("TiddlerOne")
    TiddlerOne.modifier = "AuthorOne"
    TiddlerOne.text = "c tiddler one content"
    TiddlerOne.tags = ["tagone", "tagtwo"]

    TiddlerTwo = TiddlerEntity("TiddlerTwo")
    TiddlerTwo.modifier = "AuthorTwo"
    TiddlerTwo.text = "b tiddler two content"

    TiddlerThree = TiddlerEntity("TiddlerThree")
    TiddlerThree.modifier = "AuthorThree"
    TiddlerThree.text = "a tiddler three content"
    TiddlerThree.tags = ["tagone", "tagthree"]

    return [TiddlerOne, TiddlerTwo, TiddlerThree]


def test_filter_bag_by_filter(test_env, tiddlers):
    """
    Confirm a bag will properly filter.
    """
    store = test_env["store"]
    environ = test_env["environ"]
    resolver = test_env["resolver"]
    filter_facade = test_env["filter_facade"]

    bagfour = BagEntity("bagfour")
    store.put(bagfour)
    bagfour.store = store
    for tiddler in tiddlers:
        tiddler.bag = "bagfour"
        store.put(tiddler)

    filtered_tiddlers = list(
        resolver._filter_tiddlers_from_bag(
            bagfour, "select=title:TiddlerOne", environ=environ
        )
    )
    assert len(filtered_tiddlers) == 1
    assert filtered_tiddlers[0].title == "TiddlerOne"

    filtered_tiddlers = list(
        resolver._filter_tiddlers_from_bag(
            bagfour, "select=tag:tagone", environ=environ
        )
    )
    assert len(filtered_tiddlers) == 2

    filters, thing = filter_facade.parse_for_filters(
        "select=tag:tagone;select=title:TiddlerThree", environ=environ
    )
    filtered_tiddlers = list(
        resolver._filter_tiddlers_from_bag(bagfour, filters, environ=environ)
    )
    assert len(filtered_tiddlers) == 1
    assert filtered_tiddlers[0].title == "TiddlerThree"
