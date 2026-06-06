"""
Get coverage on specialbag handling.
"""

import pytest
from tiddlyweb.config import config
from tiddlyweb.control import get_tiddlers_from_recipe
from tiddlyweb.model.bag import Bag
from tiddlyweb.model.recipe import Recipe
from tiddlyweb.model.tiddler import Tiddler

from .fixtures import get_store


def get_x_tiddlers(environ, name):
    for title in ["alpha", "beta", "gamma"]:
        yield Tiddler(title, name)


def get_x_tiddler(environ, tiddler):
    tiddler.text = tiddler.title
    return tiddler


def spector(environ, bagname):
    """
    Simple special bag detector.
    """

    def curry(environ, func):
        def actor(bag):
            return func(environ, bag)

        return actor

    if bagname.startswith("X"):
        return curry(environ, get_x_tiddlers), curry(environ, get_x_tiddler)
    return None


@pytest.fixture(scope="module")
def store():
    """Sets up the special bag detector and yields the configured store."""
    config["special_bag_detectors"] = [spector]
    return get_store(config)


def test_two_bags(store):
    bag_normal = Bag("normal")
    store.put(bag_normal)
    tiddler_normal = Tiddler("thing", "normal")
    tiddler_normal.text = "hi"
    store.put(tiddler_normal)

    tiddlers = store.list_bag_tiddlers(bag_normal)
    assert "thing" in (tiddler.title for tiddler in tiddlers)

    bag_special = Bag("Xnine")
    tiddlers = store.list_bag_tiddlers(bag_special)
    assert "alpha" in (tiddler.title for tiddler in tiddlers)

    tiddler = Tiddler("alpha", "Xnine")
    tiddler = store.get(tiddler)
    assert tiddler.text == "alpha"


def test_recipe_with_special(store):
    recipe = Recipe("special")
    recipe.set_recipe([("normal", ""), ("Xnine", "")])
    recipe.store = store

    environ = {"tiddlyweb.config": config}
    tiddlers = list(get_tiddlers_from_recipe(recipe, environ))

    assert len(tiddlers) == 4
    tiddler_titles = {tiddler.title for tiddler in tiddlers}
    assert "thing" in tiddler_titles
    assert "alpha" in tiddler_titles
    assert "beta" in tiddler_titles
    assert "gamma" in tiddler_titles

    # roundtrip the recipes with a special
    store.put(recipe)
    recipe2 = store.get(Recipe("special"))

    assert recipe.get_recipe() == recipe2.get_recipe()