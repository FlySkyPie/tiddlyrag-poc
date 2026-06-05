"""
Tests for parts of control.py not otherwise covered by
tests.
"""

from unittest.mock import MagicMock
from typing import Any
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.filters.select import SelectFilter
from tiddlymicroweb.domain.filters.sort import SortFilter
from tiddlymicroweb.domain.filters.facade import FilterFacade
from tiddlymicroweb.domain.protocols.indexer import IndexerProtocol
from tiddlymicroweb.domain.filters.errors import FilterIndexRefused

from ..bag.entity import BagEntity
from ..recipe.entity import RecipeEntity
from ..tiddler.entity import TiddlerEntity
from ..store.errors import NoBagError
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

    environ["tiddlyweb.store"] = store

    yield {"environ": environ, "store": store}


@pytest.fixture(scope="module")
def test_store():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)

    return store


def test_determine_bag_for_tiddler(test_env, test_store: StoreFacade):
    select_filter = SelectFilter(test_store)
    sort_filter = SortFilter(test_store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    resolver = OverlayResolver(filter_facade)

    recipe = RecipeEntity("example")
    recipe.set_recipe([("bagone", ""), ("bagtwo", "select=title:monkey")])

    tiddler = TiddlerEntity("happy")
    bag = resolver.determine_bag_for_tiddler(recipe, tiddler)
    assert bag.name == "bagone"

    tiddler = TiddlerEntity("monkey")
    bag = resolver.determine_bag_for_tiddler(recipe, tiddler)
    assert bag.name == "bagtwo"

    recipe.set_recipe(
        [("bagone", "select=tag:foo"), ("bagtwo", "select=title:monkeys")]
    )

    with pytest.raises(NoBagError):
        resolver.determine_bag_for_tiddler(recipe, tiddler)


def test_bag_object_in_recipe(test_env):
    mock_store = MagicMock()
    select_filter = SelectFilter(mock_store)
    sort_filter = SortFilter(mock_store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    resolver = OverlayResolver(filter_facade)

    store = test_env["store"]
    environ = test_env["environ"]

    bag = BagEntity("fwoop")
    store.put(bag)
    tiddler = TiddlerEntity("swell", "fwoop")
    tiddler.text = "hi"
    store.put(tiddler)

    recipe = RecipeEntity("heyo")
    recipe.set_recipe([(bag, "")])
    recipe.store = store
    tiddlers = list(resolver.get_tiddlers_from_recipe(recipe, environ))

    assert len(tiddlers) == 1
    assert tiddlers[0].title == "swell"
    assert tiddlers[0].bag == "fwoop"


def test_index_query_in_recipe(test_env):
    mock_store = MagicMock()
    select_filter = SelectFilter(mock_store)
    sort_filter = SortFilter(mock_store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    resolver = OverlayResolver(filter_facade)

    store = test_env["store"]
    environ = test_env["environ"]

    bag = BagEntity("noop")
    store.put(bag)
    tiddler = TiddlerEntity("dwell", "noop")
    store.put(tiddler)

    recipe = RecipeEntity("coolio")
    recipe.set_recipe([("noop", ""), ("fwoop", "")])
    recipe.store = store

    tiddler = TiddlerEntity("swell")
    with pytest.raises(Exception):
        resolver.determine_bag_from_recipe(recipe, tiddler, environ)

    class StubIndexer(IndexerProtocol):
        def __init__(self, store: StoreFacade) -> None:
            super().__init__()
            self.store = store

        def index_query(self, environ, **kwords):
            bag_name, tiddler_title = kwords["id"].split(":", 1)
            if bag_name == "fwoop":
                if tiddler_title == "swell":
                    yield self.store.get(TiddlerEntity("swell", "fwoop"))
            raise FilterIndexRefused("bad stuff")

    resolver.indexer = StubIndexer(store)

    bag = resolver.determine_bag_from_recipe(recipe, tiddler, environ)
    assert bag.name == "fwoop"

    tiddler = TiddlerEntity("dwell")
    bag = resolver.determine_bag_from_recipe(recipe, tiddler, environ)
    assert bag.name == "noop"

    tiddler = TiddlerEntity("carnaby")  # nowhere
    with pytest.raises(NoBagError):
        resolver.determine_bag_from_recipe(recipe, tiddler, environ)


def test_readable_tiddlers_by_bag(test_env):
    mock_store = MagicMock()
    select_filter = SelectFilter(mock_store)
    sort_filter = SortFilter(mock_store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    resolver = OverlayResolver(filter_facade)

    store = test_env["store"]

    bagone = BagEntity("cdentread")
    bagone.policy.read = ["cdent"]
    store.put(bagone)
    bagtwo = BagEntity("fndread")
    bagtwo.policy.read = ["fnd"]
    store.put(bagtwo)
    bagthree = BagEntity("allread")
    store.put(bagthree)

    count = 0
    tiddlers = []
    for bag in ["cdent", "fnd", "all", "cdent", "fnd", "all", "notreal"]:
        count += 1
        tiddler = TiddlerEntity("tiddler%s" % count, "%sread" % bag)
        tiddler.text = "narf"
        tiddlers.append(tiddler)

    usersign = {"name": "cdent", "roles": []}
    readable = list(resolver.readable_tiddlers_by_bag(store, tiddlers, usersign))
    assert [tiddler.title for tiddler in readable] == [
        "tiddler1",
        "tiddler3",
        "tiddler4",
        "tiddler6",
        "tiddler7",
    ]

    usersign = {"name": "fnd", "roles": []}
    readable = list(resolver.readable_tiddlers_by_bag(store, tiddlers, usersign))
    assert [tiddler.title for tiddler in readable] == [
        "tiddler2",
        "tiddler3",
        "tiddler5",
        "tiddler6",
        "tiddler7",
    ]

    usersign = {"name": "GUEST", "roles": []}
    readable = list(resolver.readable_tiddlers_by_bag(store, tiddlers, usersign))
    assert [tiddler.title for tiddler in readable] == [
        "tiddler3",
        "tiddler6",
        "tiddler7",
    ]
