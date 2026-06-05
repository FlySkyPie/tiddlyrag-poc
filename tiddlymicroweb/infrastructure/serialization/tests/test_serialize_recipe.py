"""
Test turning a recipe into other forms.
"""
from unittest.mock import MagicMock
import pytest
import simplejson

from tiddlymicroweb.domain.protocols.url_helper import UrlHelperInterface
from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ..facade import SerializationFacade
from ..helpers.html import HtmlSerialization
from ..helpers.json import JsonSerialization
from ..helpers.text import TextSerialization
from ...recipe.entity import RecipeEntity
from ...wikitext.facade import WikitextFacade
from ...wikitext.helpers.raw import WikitextHelper


# --- Test Data & Expected Outputs ---

RECIPE_LIST = [
    ('bagone', 'select=title:TiddlerOne'),
    ('bagtwo', 'select=title:TiddlerTwo'),
    ('bagthree', 'select=tag:tagone;select=tag:tagthree'),
]

EXPECTED_HTML_STRING = """<div id="recipedesc" class="description">Courage of Bags</div>
<ul id="recipe" class="listing">
<li><a href="/bags/bagone/tiddlers?select=title:TiddlerOne">bag: bagone filter:select=title:TiddlerOne</a></li>
<li><a href="/bags/bagtwo/tiddlers?select=title:TiddlerTwo">bag: bagtwo filter:select=title:TiddlerTwo</a></li>
<li><a href="/bags/bagthree/tiddlers?select=tag:tagone;select=tag:tagthree">bag: bagthree filter:select=tag:tagone;select=tag:tagthree</a></li>
</ul>"""


# --- Fixtures ---


@pytest.fixture
def base_recipe():
    """Provides a fresh recipe pre-populated with a standard recipe list."""
    recipe = RecipeEntity(name='testrecipe')
    recipe.set_recipe(RECIPE_LIST)
    return recipe


# --- Tests ---


def test_simple_recipe():
    recipe = RecipeEntity('other')
    recipe.set_recipe([('bagbuzz', '')])
    recipe.policy.manage = ['a']
    recipe.policy.read = ['b']
    recipe.policy.create = ['c']
    recipe.policy.delete = ['d']
    recipe.policy.owner = 'e'

    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    specialbag_mock.get_bag_retriever.return_value = None
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    serializer.object = recipe
    string = serializer.to_string()

    new_recipe = RecipeEntity('other')
    serializer.object = new_recipe
    serializer.from_string(string)

    assert recipe.get_recipe() == new_recipe.get_recipe()

    # Verify unequal recipes act as expected
    recipe = RecipeEntity('other')
    recipe.set_recipe([('bagboom', '')])
    assert recipe != new_recipe


def test_json_recipe():
    """JSON serializer roundtrips successfully."""
    recipe = RecipeEntity('other')
    recipe.set_recipe([('bagbuzz', '')])
    recipe.policy.manage = ['a']
    recipe.policy.read = ['b']
    recipe.policy.create = ['c']
    recipe.policy.delete = ['d']
    recipe.policy.owner = 'e'

    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = JsonSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    serializer.object = recipe
    string = serializer.to_string()

    other_recipe = RecipeEntity('other')
    serializer.object = other_recipe
    serializer.from_string(string)

    serializer.object = other_recipe
    other_string = serializer.to_string()

    assert string == other_string


def test_generated_html(base_recipe):
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = HtmlSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    base_recipe.desc = 'Courage of Bags'
    serializer.object = base_recipe
    string = serializer.to_string()

    assert EXPECTED_HTML_STRING in string
    assert EXPECTED_HTML_STRING in f'{serializer}'


def test_text_list():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    specialbag_mock.get_bag_retriever.return_value = None
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    recipes = [RecipeEntity(f'recipe{name}') for name in range(2)]
    string = ''.join(serializer.list_recipes(recipes))

    assert string == 'recipe0\nrecipe1\n'


def test_html_list():
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = HtmlSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    recipes = [RecipeEntity(f'recipe{name}') for name in range(2)]
    string = ''.join(serializer.list_recipes(recipes))

    assert 'href="recipes/recipe0' in string
    assert 'href="recipes/recipe1' in string