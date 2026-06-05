"""
Tests for parts of control.py not otherwise covered by
tests.
"""

import pytest

from tiddlyweb.config import config

from ..overlay.resolver import OverlayResolver
from ..bag.entity import BagEntity
from ..recipe.entity import RecipeEntity
from ..tiddler.entity import TiddlerEntity
from ..store.errors import NoBagError

from .fixtures import get_store

# TODO Using `OverlayResolver` replace :
# determine_bag_for_tiddler, 
# get_tiddlers_from_recipe, 
# determine_bag_from_recipe, 
# readable_tiddlers_by_bag,

@pytest.fixture(scope="module")
def test_env():
    """Sets up the module-level environment and store, and ensures cleanup after tests."""
    environ = {'tiddlyweb.config': config}
    store = get_store(config)
    environ['tiddlyweb.store'] = store
    
    yield {
        'environ': environ,
        'store': store
    }
    
    # Teardown logic
    try:
        del config['indexer']
    except KeyError:
        pass


def test_determine_bag_for_tiddler():
    recipe = RecipeEntity('example')
    recipe.set_recipe([
        ('bagone', u''),
        ('bagtwo', u'select=title:monkey')
    ])

    tiddler = TiddlerEntity('happy')
    bag = determine_bag_for_tiddler(recipe, tiddler)
    assert bag.name == 'bagone'

    tiddler = TiddlerEntity('monkey')
    bag = determine_bag_for_tiddler(recipe, tiddler)
    assert bag.name == 'bagtwo'

    recipe.set_recipe([
        ('bagone', u'select=tag:foo'),
        ('bagtwo', u'select=title:monkeys')
    ])

    with pytest.raises(NoBagError):
        determine_bag_for_tiddler(recipe, tiddler)


def test_bag_object_in_recipe(test_env):
    store = test_env['store']
    environ = test_env['environ']

    bag = BagEntity('fwoop')
    store.put(bag)
    tiddler = TiddlerEntity('swell', 'fwoop')
    tiddler.text = 'hi'
    store.put(tiddler)

    recipe = RecipeEntity('heyo')
    recipe.set_recipe([(bag, '')])
    recipe.store = store
    tiddlers = list(get_tiddlers_from_recipe(recipe, environ))
    
    assert len(tiddlers) == 1
    assert tiddlers[0].title == 'swell'
    assert tiddlers[0].bag == 'fwoop'


def test_index_query_in_recipe(test_env):
    store = test_env['store']
    environ = test_env['environ']
    config['indexer'] = 'test.indexernot'

    bag = BagEntity('noop')
    store.put(bag)
    tiddler = TiddlerEntity('dwell', 'noop')
    store.put(tiddler)

    recipe = RecipeEntity('coolio')
    recipe.set_recipe([('noop', u''), ('fwoop', u'')])
    recipe.store = store

    tiddler = TiddlerEntity('swell')
    with pytest.raises(ImportError):
        determine_bag_from_recipe(recipe, tiddler, environ)

    config['indexer'] = 'test.indexer'
    bag = determine_bag_from_recipe(recipe, tiddler, environ)
    assert bag.name == 'fwoop'

    tiddler = TiddlerEntity('dwell')
    bag = determine_bag_from_recipe(recipe, tiddler, environ)
    assert bag.name == 'noop'

    tiddler = TiddlerEntity('carnaby')  # nowhere
    with pytest.raises(NoBagError):
        determine_bag_from_recipe(recipe, tiddler, environ)


def test_readable_tiddlers_by_bag(test_env):
    store = test_env['store']

    bagone = BagEntity('cdentread')
    bagone.policy.read = ['cdent']
    store.put(bagone)
    bagtwo = BagEntity('fndread')
    bagtwo.policy.read = ['fnd']
    store.put(bagtwo)
    bagthree = BagEntity('allread')
    store.put(bagthree)

    count = 0
    tiddlers = []
    for bag in ['cdent', 'fnd', 'all', 'cdent', 'fnd', 'all', 'notreal']:
        count += 1
        tiddler = TiddlerEntity('tiddler%s' % count, '%sread' % bag)
        tiddler.text = 'narf'
        tiddlers.append(tiddler)

    usersign = {'name': 'cdent', 'roles': []}
    readable = list(readable_tiddlers_by_bag(store, tiddlers, usersign))
    assert [tiddler.title for tiddler in readable] == [
        'tiddler1', 'tiddler3', 'tiddler4', 'tiddler6', 'tiddler7'
    ]

    usersign = {'name': 'fnd', 'roles': []}
    readable = list(readable_tiddlers_by_bag(store, tiddlers, usersign))
    assert [tiddler.title for tiddler in readable] == [
        'tiddler2', 'tiddler3', 'tiddler5', 'tiddler6', 'tiddler7'
    ]

    usersign = {'name': 'GUEST', 'roles': []}
    readable = list(readable_tiddlers_by_bag(store, tiddlers, usersign))
    assert [tiddler.title for tiddler in readable] == [
        'tiddler3', 'tiddler6', 'tiddler7'
    ]