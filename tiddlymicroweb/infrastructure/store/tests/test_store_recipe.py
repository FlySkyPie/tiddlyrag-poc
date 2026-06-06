"""
Store and retrieve a recipe.

See about doing this lazily.
"""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...recipe.entity import RecipeEntity
from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper
from ..errors import NoRecipeError


@pytest.fixture(scope="module")
def store_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    return MemTextStoreHelper(serializer)


@pytest.fixture(scope="module")
def store(store_helper):
    return StoreFacade(store_helper)


recipe_list_string = [
    ["bagone", "select=title:TiddlerOne"],
    ["bagtwo", "select=title:TiddlerTwo"],
    ["bagthree", "select=tag:tagone;select=tag:tagthree"],
]


def test_recipe_put(store: StoreFacade, store_helper: MemTextStoreHelper):
    recipe = RecipeEntity("testrecipe")
    recipe.desc = "I enjoy being stored"
    recipe.set_recipe(recipe_list_string)
    store.put(recipe)

    assert store_helper.mem_fs.exists("/store/recipes/testrecipe")


def test_recipe_get(store: StoreFacade):
    stored_recipe = RecipeEntity("testrecipe")
    stored_recipe = store.get(stored_recipe)

    assert stored_recipe.get_recipe() == recipe_list_string


def test_recipe_delete(store: StoreFacade, store_helper: MemTextStoreHelper):
    recipe = RecipeEntity("deleteme")
    recipe.desc = "delete me please"
    store.put(recipe)

    stored_recipe = RecipeEntity("deleteme")
    stored_recipe = store.get(stored_recipe)
    assert stored_recipe.desc == "delete me please"

    deleted_recipe = RecipeEntity("deleteme")
    store.delete(deleted_recipe)

    with pytest.raises(NoRecipeError):
        store.get(deleted_recipe)
    with pytest.raises(NoRecipeError):
        store.delete(deleted_recipe)


def test_recipe_no_recipe(store: StoreFacade):
    recipe = RecipeEntity("testrecipe2")
    recipe.desc = "I enjoy being stored"
    store.put(recipe)

    stored_recipe = RecipeEntity("testrecipe2")
    stored_recipe = store.get(stored_recipe)

    assert stored_recipe.desc == recipe.desc


def test_list(store: StoreFacade):
    recipe = RecipeEntity("testrecipe3")
    store.put(recipe)
    recipes = list(store.list_recipes())

    assert len(recipes) == 3
    assert "testrecipe" in [recipe.name for recipe in recipes]
    assert "testrecipe2" in [recipe.name for recipe in recipes]
    assert "testrecipe3" in [recipe.name for recipe in recipes]


def test_recipe_weird_bag(store: StoreFacade):
    recipe = RecipeEntity("weirdbags")
    recipe.set_recipe([
        ["foo/bar", ""],
        ["zam/boom", ""],
    ])
    store.put(recipe)

    new_recipe = RecipeEntity("weirdbags")
    new_recipe = store.get(new_recipe)
    bags = [bag for bag, filter_value in new_recipe.get_recipe()]
    assert bags == ["foo/bar", "zam/boom"]


def test_recipe_bad_name(store: StoreFacade):
    recipe = RecipeEntity("../badname")
    with pytest.raises(NoRecipeError):
        store.put(recipe)
    with pytest.raises(NoRecipeError):
        store.get(recipe)
