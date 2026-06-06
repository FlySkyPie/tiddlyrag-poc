"""
Store and retrieve a bag.

See about doing this lazily.
"""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...bag.entity import BagEntity
from ...tiddler.entity import TiddlerEntity
from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper
from ..errors import NoBagError


@pytest.fixture(scope="module")
def store_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    return MemTextStoreHelper(serializer)


@pytest.fixture(scope="module")
def store(store_helper):
    return StoreFacade(store_helper)


@pytest.fixture(scope="module")
def bagone():
    return BagEntity(name="bagone")


def test_simple_put(store: StoreFacade, store_helper: MemTextStoreHelper):
    bagone = BagEntity("bagone")
    bagone.desc = "I enjoy being stored"
    store.put(bagone)

    assert store_helper.mem_fs.exists("/store/bags/bagone")
    assert store_helper.mem_fs.exists("/store/bags/bagone/policy")
    assert store_helper.mem_fs.exists("/store/bags/bagone/description")
    assert store_helper.mem_fs.exists("/store/bags/bagone/tiddlers")


def test_simple_get(store: StoreFacade, bagone: BagEntity):
    tiddler = TiddlerEntity("TiddlerOne")
    tiddler.bag = "bagone"
    tiddler.text = "c tiddler one content"
    tiddler.tags = ["tagone", "tagtwo"]
    store.put(tiddler)

    bag = BagEntity("bagone")
    bag = store.get(bag)

    the_tiddler = next(store.list_bag_tiddlers(bag))
    assert bag.policy.read == bagone.policy.read
    assert bag.policy.write == bagone.policy.write
    assert bag.policy.create == bagone.policy.create
    assert bag.policy.delete == bagone.policy.delete
    assert bag.policy.manage == bagone.policy.manage
    assert bag.policy.owner == bagone.policy.owner
    assert bag.desc == "I enjoy being stored"

    the_tiddler = store.get(the_tiddler)
    assert the_tiddler.title == tiddler.title
    assert sorted(the_tiddler.tags) == sorted(tiddler.tags)


def test_failed_get(store: StoreFacade):
    bag = BagEntity("bagnine")
    with pytest.raises(NoBagError):
        store.get(bag)


def test_delete(store: StoreFacade, store_helper: MemTextStoreHelper):
    bag = BagEntity("deleteme")
    bag.desc = "delete me please"
    store.put(bag)

    stored_bag = BagEntity("deleteme")
    stored_bag = store.get(stored_bag)
    assert stored_bag.desc == "delete me please"

    deleted_bag = BagEntity("deleteme")
    store.delete(deleted_bag)

    with pytest.raises(NoBagError):
        store.get(deleted_bag)
    with pytest.raises(NoBagError):
        store.delete(deleted_bag)


def test_list(store: StoreFacade):
    bag = BagEntity("bagtwo")
    store.put(bag)
    bags = list(store.list_bags())

    assert len(bags) == 2
    assert "bagone" in [bag.name for bag in bags]
    assert "bagtwo" in [bag.name for bag in bags]
