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
from ..recipe.entity import RecipeEntity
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

    # Start muchdata ======
    def create_bag(store, numeral):
        bag = BagEntity("bag%s" % numeral)
        store.put(bag)
        return bag

    def create_tiddler(store, bag, numeral):
        tiddler = TiddlerEntity("tiddler%s" % numeral)
        tiddler.bag = bag.name
        tiddler.text = "i am tiddler %s" % numeral
        tags = ["basic tag"]
        if not numeral % 2:
            tags.append("tagtwo")
        if not numeral % 3:
            tags.append("tagthree")
        if not numeral % 4:
            tags.append("tagfour")
        tiddler.tags = tags
        if tiddler.title == "tiddler8":
            tiddler.modified = "200805230303"
        store.put(tiddler)

    for bag_numeral in range(30):
        bag = create_bag(store, bag_numeral)
        for tiddler_numeral in range(10):
            create_tiddler(store, bag, tiddler_numeral)

    recipe = RecipeEntity("long")

    recipe_list: list[Any] = [("bag1", "")]
    for numeral in range(0, 30, 2):
        bag_name = "bag%s" % numeral
        filter_string = "select=title:tiddler%s" % (numeral % 10)
        if not (numeral % 10) % 3:
            filter_string = filter_string + ";select=tag:tag three"
        recipe_list.append([bag_name, filter_string])
    recipe.set_recipe(recipe_list)

    store.put(recipe)
    # End muchdata ======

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
