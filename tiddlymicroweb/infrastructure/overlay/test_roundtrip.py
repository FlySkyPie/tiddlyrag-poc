"""
Flow through the entire process we might have.

* someone sends in a tiddler to be saved in a
  bag, thinking the bag exists
  * the bag is not there, throw something
* create a bag and store it
* store that tiddler
* get it back
* diddle it
* store it again, different bag

* someone has a tiddler, but doesn't
  know where it goes
  * find the proper bag via recipe
* save to the bag
* retrieve it again
"""

from unittest.mock import MagicMock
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
from ..store.errors import NoBagError

from .resolver import OverlayResolver


recipe_list = [
    ("bagone", "select=title:TiddlerOne"),
    ("bagtwo", "select=title:TiddlerTwo"),
    ("bagthree", "select=tag:tagone;select=tag:tagthree"),
]


@pytest.fixture(scope="module")
def store_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    return MemTextStoreHelper(serializer)


@pytest.fixture(scope="module")
def store(store_helper):
    return StoreFacade(store_helper)


def test_no_bag_for_tiddler(store: StoreFacade):
    tiddler = TiddlerEntity("testnobag")
    tiddler.text = "no bag here"
    tiddler.bag = "no bag of this name"

    with pytest.raises(NoBagError):
        store.put(tiddler)


def test_put_and_get_tiddler(store: StoreFacade):
    tiddler = TiddlerEntity("testbag")
    tiddler.text = "bag1 here"
    bag = BagEntity("bag1")
    tiddler.bag = "bag1"

    store.put(bag)
    store.put(tiddler)

    new_tiddler = TiddlerEntity("testbag")
    new_tiddler.bag = "bag1"
    new_tiddler = store.get(new_tiddler)

    assert new_tiddler.text == "bag1 here"


def test_get_diddle_put_tiddler(
    store: StoreFacade,
    store_helper: MemTextStoreHelper,
):
    new_tiddler = TiddlerEntity("testbag")
    new_tiddler.bag = "bag1"
    new_tiddler = store.get(new_tiddler)

    new_tiddler.bag = "bag2"
    new_tiddler.text = "bag2 here"

    with pytest.raises(NoBagError):
        store.put(new_tiddler)

    bag = BagEntity("bag2")
    store.put(bag)

    store.put(new_tiddler)

    # TODO Refactoring to check from `mem_fs`
    store_helper.mem_fs
    # assert os.path.exists('store/bags/bag2/tiddlers/testbag')
    # assert os.path.exists('store/bags/bag1/tiddlers/testbag')


def test_tiddler_unique_by_bags(store: StoreFacade):
    tiddler_one = TiddlerEntity("testbag")
    tiddler_one.bag = "bag1"
    tiddler_two = TiddlerEntity("testbag")
    tiddler_two.bag = "bag2"

    assert tiddler_one.text == tiddler_two.text == ""

    tiddler_one = store.get(tiddler_one)
    tiddler_two = store.get(tiddler_two)

    assert tiddler_one.text != tiddler_two.text


def test_put_recipe(
    store: StoreFacade,
    store_helper: MemTextStoreHelper,
):
    recipe = RecipeEntity("cookies")
    recipe.set_recipe(recipe_list)

    store.put(recipe)

    # TODO Refactoring to check from `mem_fs`
    store_helper.mem_fs
    # assert os.path.exists("store/recipes/cookies")


def test_where_this_tiddler(
    store: StoreFacade,
    store_helper: MemTextStoreHelper,
):
    select_filter = SelectFilter(store)
    sort_filter = SortFilter(store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    resolver = OverlayResolver(filter_facade)

    tiddler_lonely = TiddlerEntity("TiddlerOne")
    tiddler_lonely.text = "tiddlerincookiesyay"

    recipe = RecipeEntity("cookies")
    recipe = store.get(recipe)

    bag = resolver.determine_bag_for_tiddler(recipe, tiddler_lonely)

    assert bag.name == "bagone"

    tiddler_lonely.bag = bag.name
    try:
        store.put(tiddler_lonely)
    except NoBagError:
        store.put(bag)
        store.put(tiddler_lonely)

    # TODO Refactoring to check from `mem_fs`
    store_helper.mem_fs
    # assert os.path.exists('store/bags/bagone/tiddlers/TiddlerOne')
