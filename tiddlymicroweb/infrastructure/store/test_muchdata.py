"""
Make a big data store and see what we learn
from playing with it.
"""

from unittest.mock import MagicMock
from typing import Any
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.protocols.url_helper import UrlHelperInterface
from tiddlymicroweb.domain.filters.select import SelectFilter
from tiddlymicroweb.domain.filters.sort import SortFilter
from tiddlymicroweb.domain.filters.facade import FilterFacade

from ..bag.entity import BagEntity
from ..recipe.entity import RecipeEntity
from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..serialization.helpers.html import HtmlSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper
from ..wikitext.facade import WikitextFacade
from ..wikitext.helpers.raw import WikitextHelper
from ..overlay.resolver import OverlayResolver


def _muchdata(store: StoreFacade) -> None:
    """Create 30 bags each with 10 tiddlers, and a ``long`` recipe."""
    for bag_idx in range(30):
        bag = BagEntity(f"bag{bag_idx}")
        store.put(bag)
        for tid_idx in range(10):
            tiddler = TiddlerEntity(f"tiddler{tid_idx}", f"bag{bag_idx}")
            tiddler.text = f"i am tiddler {tid_idx}"
            if tid_idx == 4:
                tiddler.tags.append("tagfour")
            store.put(tiddler)

    recipe = RecipeEntity("long")
    recipe.set_recipe([("bag0", "select=title:tiddler8")])
    store.put(recipe)


@pytest.fixture(scope="module")
def test_env():
    """Set up the module-level environment, store, resolver and muchdata."""
    environ: Any = {"tiddlyweb.config": {}}

    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)

    _muchdata(store)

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


def test_many_bags_and_tiddlers(test_env: dict[str, Any]) -> None:
    """
    Create a bunch of bags and tiddlers.
    """
    store = test_env["store"]
    bags = list(store.list_bags())
    assert len(bags) == 30
    tiddlers = list(store.list_bag_tiddlers(BagEntity("bag0")))
    assert len(tiddlers) == 10


def test_long_recipe(test_env: dict[str, Any]) -> None:
    """
    Check _muchdata() stored a recipe.
    """
    store = test_env["store"]
    recipes = list(store.list_recipes())
    recipe_names = [r.name for r in recipes]
    assert "long" in recipe_names


def test_construct_from_recipe(test_env: dict[str, Any]) -> None:
    """
    Make sure the tiddlywiki that results from
    a recipe has the right stuff in it.
    """
    store = test_env["store"]
    resolver = test_env["resolver"]
    environ = test_env["environ"]

    recipe = RecipeEntity("long")
    recipe.store = store
    recipe = store.get(recipe)

    wiki_helper = MagicMock(spec=UrlHelperInterface)
    wikitext = WikitextFacade(WikitextHelper())
    html_helper = HtmlSerialization(wikitext, wiki_helper)
    serializer = SerializationFacade(html_helper)
    serializer.object = recipe
    html_text = serializer.to_string()

    assert "filter:select=title:tiddler8" in html_text


def test_get_tiddlers_from_bag(test_env: dict[str, Any]) -> None:
    """
    Make sure a bag comes to life as expected.
    """
    store = test_env["store"]

    bag = BagEntity("bag0")
    bag = store.get(bag)

    tiddlers = list(store.list_bag_tiddlers(bag))

    assert len(tiddlers) == 10
    text = ""
    for tiddler in tiddlers:
        tiddler = store.get(tiddler)
        text += tiddler.text
    assert "i am tiddler 4" in text


def test_filter_tiddlers_from_bag(test_env: dict[str, Any]) -> None:
    """
    Make sure a bag comes to life and filters as expected.
    """
    store = test_env["store"]
    resolver = test_env["resolver"]
    environ = test_env["environ"]

    bag = BagEntity("bag0")
    bag = store.get(bag)

    tiddlers = list(
        resolver._filter_tiddlers_from_bag(
            bag, "select=tag:tagfour", environ=environ
        )
    )
    assert len(tiddlers) == 3
