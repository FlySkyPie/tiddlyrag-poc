"""
Get coverage on specialbag handling.
"""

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
from ..overlay.resolver import OverlayResolver
from ..bag.entity import BagEntity
from ..recipe.entity import RecipeEntity
from ..tiddler.entity import TiddlerEntity


@pytest.fixture(scope="module")
def specialbag():
    class SpecialBag(SpecialBagInterface):
        def get_x_tiddlers(self, environ, name):
            for title in ["alpha", "beta", "gamma"]:
                yield TiddlerEntity(title, name)

        def get_x_tiddler(self, environ, tiddler):
            tiddler.text = tiddler.title
            return tiddler

        def get_bag_retriever(self, environ, bag):
            """
            Simple special bag detector.
            """

            def curry(environ, func):
                def actor(bag):
                    return func(environ, bag)

                return actor

            if bag.startswith("X"):
                return curry(environ, self.get_x_tiddlers), curry(
                    environ, self.get_x_tiddler
                )
            return None

    return SpecialBag()


@pytest.fixture(scope="module")
def store(specialbag: SpecialBagInterface):
    """Sets up the special bag detector and yields the configured store."""
    helper = TextSerialization(specialbag)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    return StoreFacade(store_helper, specialbag)


@pytest.fixture(scope="module")
def resolver(store: StoreFacade, specialbag: SpecialBagInterface):
    select_filter = SelectFilter(store)
    sort_filter = SortFilter(store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    return OverlayResolver(filter_facade, specialbag)


def test_two_bags(store: StoreFacade):
    bag_normal = BagEntity("normal")
    store.put(bag_normal)
    tiddler_normal = TiddlerEntity("thing", "normal")
    tiddler_normal.text = "hi"
    store.put(tiddler_normal)

    tiddlers = store.list_bag_tiddlers(bag_normal)
    assert "thing" in (tiddler.title for tiddler in tiddlers)

    bag_special = BagEntity("Xnine")
    tiddlers = store.list_bag_tiddlers(bag_special)
    assert "alpha" in (tiddler.title for tiddler in tiddlers)

    tiddler = TiddlerEntity("alpha", "Xnine")
    tiddler = store.get(tiddler)
    assert tiddler.text == "alpha"


def test_recipe_with_special(store: StoreFacade, resolver: OverlayResolver):
    recipe = RecipeEntity("special")
    recipe.set_recipe([("normal", ""), ("Xnine", "")])
    recipe.store = store

    environ = {"tiddlyweb.config": {}}
    tiddlers = list(resolver.get_tiddlers_from_recipe(recipe, environ))

    assert len(tiddlers) == 4
    tiddler_titles = {tiddler.title for tiddler in tiddlers}
    assert "thing" in tiddler_titles
    assert "alpha" in tiddler_titles
    assert "beta" in tiddler_titles
    assert "gamma" in tiddler_titles

    # roundtrip the recipes with a special
    store.put(recipe)
    recipe2 = store.get(RecipeEntity("special"))

    assert recipe.get_recipe() == recipe2.get_recipe()
