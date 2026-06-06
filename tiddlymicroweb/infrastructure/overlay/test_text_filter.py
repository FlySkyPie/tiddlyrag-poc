"""
Tests for a [text[<string>]] style filter.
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
    """Sets up the module-level environment and store with test data."""
    environ: Any = {"tiddlyweb.config": {}}

    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)

    # Create bag0 with 10 tiddlers named tiddler0..tiddler9
    bag = BagEntity("bag0")
    store.put(bag)
    for numeral in range(10):
        tiddler = TiddlerEntity("tiddler%s" % numeral)
        tiddler.bag = "bag0"
        tiddler.text = "i am tiddler %s" % numeral
        store.put(tiddler)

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


def test_filter_by_text(test_env: dict[str, Any]) -> None:
    """Filter bag0 tiddlers by text content."""
    store: StoreFacade = test_env["store"]
    environ = test_env["environ"]
    resolver: OverlayResolver = test_env["resolver"]

    bag = BagEntity("bag0")
    bag = store.get(bag)

    bags_tiddlers = list(store.list_bag_tiddlers(bag))
    assert len(bags_tiddlers) == 10

    found_tiddlers = list(
        resolver._filter_tiddlers_from_bag(
            bag, "select=text:tiddler 0", environ=environ
        )
    )
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == "tiddler0"


def test_filter_by_text_string(test_env: dict[str, Any]) -> None:
    """Filter bag0 tiddlers by text content using string syntax."""
    store: StoreFacade = test_env["store"]
    environ = test_env["environ"]
    resolver: OverlayResolver = test_env["resolver"]

    bag = BagEntity("bag0")
    bag = store.get(bag)

    bags_tiddlers = list(store.list_bag_tiddlers(bag))
    assert len(bags_tiddlers) == 10

    found_tiddlers = list(
        resolver._filter_tiddlers_from_bag(
            bag, "select=text:tiddler 0", environ=environ
        )
    )
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == "tiddler0"


def test_filter_by_text_string_negate(test_env: dict[str, Any]) -> None:
    """Filter bag0 tiddlers by negated text content."""
    store: StoreFacade = test_env["store"]
    environ = test_env["environ"]
    resolver: OverlayResolver = test_env["resolver"]

    bag = BagEntity("bag0")
    bag = store.get(bag)

    bags_tiddlers = list(store.list_bag_tiddlers(bag))
    assert len(bags_tiddlers) == 10

    found_tiddlers = list(
        resolver._filter_tiddlers_from_bag(
            bag, "select=text:!tiddler 0", environ=environ
        )
    )
    assert len(found_tiddlers) == 9
