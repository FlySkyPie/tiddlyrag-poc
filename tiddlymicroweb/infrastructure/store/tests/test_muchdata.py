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

from ...bag.entity import BagEntity
from ...recipe.entity import RecipeEntity
from ...tiddler.entity import TiddlerEntity
from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...serialization.helpers.html import HtmlSerialization
from ...store.facade import StoreFacade
from ...store.helpers.mem_text import MemTextStoreHelper
from ...wikitext.facade import WikitextFacade
from ...wikitext.helpers.raw import WikitextHelper
from ...overlay.resolver import OverlayResolver


def _muchdata(store: StoreFacade) -> None:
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

    def create_bag(store, numeral):
        bag = BagEntity("bag%s" % numeral)
        store.put(bag)
        return bag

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
    store: StoreFacade = test_env["store"]
    bags = list(store.list_bags())
    assert len(bags) == 30
    tiddlers = list(store.list_bag_tiddlers(BagEntity("bag0")))
    assert len(tiddlers) == 10


def test_long_recipe(test_env: dict[str, Any]) -> None:
    """
    Check _muchdata() stored a recipe.
    """
    store: StoreFacade = test_env["store"]
    recipes = list(store.list_recipes())
    recipe_names = [r.name for r in recipes]
    assert "long" in recipe_names


def test_construct_from_recipe(test_env: dict[str, Any]) -> None:
    """
    Make sure the tiddlywiki that results from
    a recipe has the right stuff in it.
    """
    store: StoreFacade = test_env["store"]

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
    store: StoreFacade = test_env["store"]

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
    store: StoreFacade = test_env["store"]
    resolver: OverlayResolver = test_env["resolver"]
    environ = test_env["environ"]

    bag = BagEntity("bag0")
    bag = store.get(bag)

    tiddlers = list(
        resolver._filter_tiddlers_from_bag(bag, "select=tag:tagfour", environ=environ)
    )
    assert len(tiddlers) == 3
