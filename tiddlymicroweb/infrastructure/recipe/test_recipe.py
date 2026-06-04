"""
Test a recipe to confirm it does all its recipe
things.
"""

import pytest
from .entity import RecipeEntity

# Kept as a module-level constant since it's used for assertions across tests
RECIPE_LIST = [
    ['bagone', 'select=title:TiddlerOne'],
    ['bagtwo', 'select=title:TiddlerTwo'],
    ['bagthree', 'select=tag:tagone;select=tag:tagthree']
]


@pytest.fixture(scope="module")
def recipe():
    """Provides a shared RecipeEntity instance for the module."""
    return RecipeEntity(name='foorecipe')


def test_recipe_name(recipe):
    assert recipe.name == 'foorecipe', 'our recipe gets its name right'


def test_set_recipe(recipe):
    """
    Confirm setting the recipe to the contents of a list.
    """
    recipe.set_recipe(RECIPE_LIST)
    assert len(recipe.get_recipe()) == 3


def test_recipe_has_description():
    """
    Confirm a recipe can set and use a description.
    """
    recipe_instance = RecipeEntity('hasbeen', desc='monkey puzzle')

    assert recipe_instance.name == 'hasbeen'
    assert recipe_instance.desc == 'monkey puzzle'

    recipe_instance.desc = 'collapsing sideburns'
    assert recipe_instance.desc == 'collapsing sideburns'


def test_get_recipe_list(recipe):
    """
    Get a representation of the recipe, a list of bag + filter URLs.

    Note that you can just use the object itself if you want.
    """
    rlist = recipe.get_recipe()
    assert rlist == RECIPE_LIST


def test_get_recipe_list_templated_bag():
    recipe_instance = RecipeEntity('tr')
    recipe_instance.set_recipe([('{{ user }}', '')])
    recipe_result = recipe_instance.get_recipe({'user': 'testuser'})
    assert recipe_result[0][0] == 'testuser'


def test_get_recipe_list_templated_filter():
    recipe_instance = RecipeEntity('tr')
    recipe_instance.set_recipe([('system', 'modifier={{ user }}')])
    recipe_result = recipe_instance.get_recipe({'user': 'testuser'})
    assert recipe_result[0][1] == 'modifier=testuser'


def test_get_recipe_list_templated_filter2():
    recipe_instance = RecipeEntity('tr')
    recipe_instance.set_recipe([('system', 'modifier={{ user }};creator={{ user }}')])
    recipe_result = recipe_instance.get_recipe({'user': 'testuser'})
    assert recipe_result[0][1] == 'modifier=testuser;creator=testuser'


def test_get_recipe_list_templated_bag_filter():
    recipe_instance = RecipeEntity('tr')
    recipe_instance.set_recipe([('{{ bagname }}', 'modifier={{ user }}')])
    recipe_result = recipe_instance.get_recipe({'user': 'testuser', 'bagname': 'foobar'})
    assert recipe_result[0][1] == 'modifier=testuser'
    assert recipe_result[0][0] == 'foobar'


def test_get_recipe_list_templated_bag_filter_defaulted_bag():
    recipe_instance = RecipeEntity('tr')
    recipe_instance.set_recipe([('{{ bagname:common }}', 'modifier={{ user }}')])
    recipe_result = recipe_instance.get_recipe({'user': 'testuser'})
    assert recipe_result[0][1] == 'modifier=testuser'
    assert recipe_result[0][0] == 'common'


def test_recipe_policy():
    policy_recipe = RecipeEntity(name='policed')
    # test them all even though only manage is really used
    policy_recipe.policy.manage = ['a']
    policy_recipe.policy.read = ['b']
    policy_recipe.policy.create = ['c']
    policy_recipe.policy.delete = ['d']
    policy_recipe.policy.owner = 'e'

    assert policy_recipe.policy.manage == ['a']
    assert policy_recipe.policy.read == ['b']
    assert policy_recipe.policy.create == ['c']
    assert policy_recipe.policy.delete == ['d']
    assert policy_recipe.policy.owner == 'e'