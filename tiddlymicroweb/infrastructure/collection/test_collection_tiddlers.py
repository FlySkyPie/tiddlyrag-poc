"""
Start building tests for the concept of a tiddler collection,
which is likely a subclass of a generic collection.

A collection provides:

* way to add a thing
* way to get a hash of the things in it
* way to get stuff out
"""

from unittest.mock import MagicMock
from typing import Any
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ..bag.entity import BagEntity
from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper

from .collection import CollectionEntity
from .tiddlers import TiddlersEntity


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

    yield {
        "environ": environ,
        "store": store,
    }


def test_create_collection():
    collection = CollectionEntity()
    assert isinstance(collection, CollectionEntity)


def test_collection_title():
    collection = CollectionEntity("barney")
    assert collection.title == "barney"


def test_add_thing():
    collection = CollectionEntity()
    collection.add("monkey")
    assert "monkey" in collection


def test_hash_things():
    collection = CollectionEntity()

    collection.add("monkey")
    assert "monkey" in collection

    mdigest = collection.hexdigest()
    assert mdigest

    collection.add("cow")
    assert "cow" in collection

    cdigest = collection.hexdigest()
    assert cdigest
    assert mdigest != cdigest


def test_get_things():
    collection = CollectionEntity()
    collection.add("monkey")
    collection.add("cow")
    all = list(collection)
    assert all == ["monkey", "cow"]


def test_tiddler_collection():
    tiddlers = TiddlersEntity()
    n = 4
    for title in ["how", "now", "cow"]:
        n = n - 1
        tiddler = TiddlerEntity(title, "bag")
        tiddler.modified = n
        tiddlers.add(tiddler)
    modified = tiddlers.modified
    assert ["how", "now", "cow"] == list(tiddler.title for tiddler in tiddlers)
    assert modified == "30000000000000"


def test_tiddler_racing(test_env):
    store: StoreFacade = test_env["store"]

    def race_tiddlers(bag_name, count=2, intitles=["x", "z"], outtitles=["y"]):
        bag = BagEntity(bag_name)
        store.put(bag)
        tiddlers = TiddlersEntity(store=store)

        for title in ["x", "y", "z"]:
            tiddler = TiddlerEntity(title, "foo")
            store.put(tiddler)
            tiddlers.add(tiddler)

        tiddler = TiddlerEntity("y", "foo")
        store.delete(tiddler)

        tids = list(tiddlers)
        assert len(tids) == count
        for title in intitles:
            assert title in [tid.title for tid in tids]
        for title in outtitles:
            assert title not in [tid.title for tid in tids]

    # stored_config = config.get("collections.use_memory")
    # config["collections.use_memory"] = False
    race_tiddlers("foo")

    # Legacy "memory mode", not longer spoort
    # config["collections.use_memory"] = True
    # race_tiddlers("bar", count=3, intitles=["x", "y", "z"], outtitles=[])
    # store.delete(BagEntity("foo"))
    # store.delete(BagEntity("bar"))
    # config["collections.use_memory"] = stored_config


def test_tiddlers_container():
    tiddlers = TiddlersEntity()

    assert not tiddlers.is_search
    assert not tiddlers.is_revisions
    assert not tiddlers.bag
    assert not tiddlers.recipe

    tiddlers = TiddlersEntity(bag="foobar")
    assert tiddlers.bag == "foobar"
    assert not tiddlers.recipe

    tiddlers = TiddlersEntity(recipe="foobar")
    assert tiddlers.recipe == "foobar"
    assert not tiddlers.bag
