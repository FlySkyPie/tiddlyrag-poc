"""
Tests to ensure that extra template variables in the recipe
are picked up in control.recipe_template.
"""

import pytest
from unittest.mock import MagicMock

from tiddlymicroweb.domain.filters.select import SelectFilter
from tiddlymicroweb.domain.filters.sort import SortFilter
from tiddlymicroweb.domain.filters.facade import FilterFacade
from tiddlymicroweb.infrastructure.overlay.resolver import OverlayResolver

from .entity import RecipeEntity


@pytest.fixture
def mock_environ():
    """Provides a standard mock environment dictionary for testing templates."""
    return {
        'tiddlyweb.recipe_template': {
            'foo': 'bar'
        },
        'tiddlyweb.usersign': {
            'name': 'JohnSmith'
        }
    }


@pytest.fixture
def overlay_resolver():
    """Provides an OverlayResolver instance for testing."""
    mock_store = MagicMock()
    select_filter = SelectFilter(mock_store)
    sort_filter = SortFilter(mock_store)
    filter_facade = FilterFacade(select_filter, sort_filter)
    return OverlayResolver(filter_facade)


def test_get_template_from_recipe_template(mock_environ, overlay_resolver):
    """Ensure extra template variables and user signatures are correctly resolved."""
    template = overlay_resolver.recipe_template(mock_environ)
    
    assert template['user'] == 'JohnSmith'
    assert template['foo'] == 'bar'


def test_get_recipe(mock_environ, overlay_resolver):
    """Verify that recipes are correctly generated both before and after template filling."""
    recipe = RecipeEntity('templated')
    recipe.set_recipe([
        ('common', 'select=topic:{{ id:default }}'),
        ('{{ user }}', ''),
        ('system', '')
    ])

    # Test raw recipe before filling
    stuff = recipe.get_recipe()
    assert stuff[0][1] == 'select=topic:{{ id:default }}'
    assert stuff[1][0] == '{{ user }}'

    # Test recipe after filling template variables
    filled = recipe.get_recipe(overlay_resolver.recipe_template(mock_environ))
    assert filled[0][1] == 'select=topic:default'
    assert filled[1][0] == 'JohnSmith'