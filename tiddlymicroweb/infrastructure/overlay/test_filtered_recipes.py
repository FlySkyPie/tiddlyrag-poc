from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.filters.select import SelectFilter
from tiddlymicroweb.domain.filters.sort import SortFilter
from tiddlymicroweb.domain.filters.facade import FilterFacade

from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper

from ..tiddler.entity import TiddlerEntity
from ..bag.entity import BagEntity
from ..recipe.entity import RecipeEntity
from .resolver import OverlayResolver


@pytest.fixture(scope="module")
def store():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    return StoreFacade(store_helper)


def test_in_a_recipe(store: StoreFacade):
    select_filter = SelectFilter(store)
    sort_filter = SortFilter(store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    resolver = OverlayResolver(filter_facade)

    bag = BagEntity("hi")
    store.put(bag)
    tiddler = TiddlerEntity("thing1", "hi")
    tiddler.tags = ["research"]
    store.put(tiddler)
    tiddler = TiddlerEntity("thing2", "hi")
    store.put(tiddler)

    recipe1 = RecipeEntity("oi")
    recipe1.set_recipe([("hi", "select=tag:research")])
    recipe1.store = store
    recipe2 = RecipeEntity("boi")
    recipe2.set_recipe([("hi", "")])
    recipe2.store = store
    environ = {"tiddlyweb.store": store}
    tiddlers = list(resolver.get_tiddlers_from_recipe(recipe1, environ))
    assert len(tiddlers) == 1
    tiddlers = list(resolver.get_tiddlers_from_recipe(recipe2, environ))
    assert len(tiddlers) == 2
