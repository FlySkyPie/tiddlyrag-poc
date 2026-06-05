"""
Test turning a bag into other forms.
"""

import pytest
import simplejson

from tiddlyweb.serializer import Serializer
from tiddlyweb.model.bag import Bag
from tiddlyweb.config import config

from .fixtures import bagfour, tiddler_collection, reset_textstore


@pytest.fixture(scope="module", autouse=True)
def setup_store():
    """Automatically resets the textstore before running module tests."""
    reset_textstore()


@pytest.fixture
def revision_collection():
    """Fixture to safely handle the temporary state mutation of is_revisions."""
    tiddler_collection.is_revisions = True
    yield tiddler_collection
    tiddler_collection.is_revisions = False


def test_generate_json():
    serializer = Serializer('json')
    bagfour.desc = 'a tasty little bag'
    bagfour.policy.manage = ['NONE']
    serializer.object = bagfour
    
    string = serializer.to_string()
    data = simplejson.loads(string)

    assert data['policy']['manage'] == ['NONE']
    assert data['desc'] == 'a tasty little bag'


def test_generated_string():
    serializer = Serializer('text')
    string = ''.join(serializer.list_tiddlers(tiddler_collection))

    assert 'TiddlerOne' in string
    assert 'TiddlerTwo' in string
    assert 'TiddlerThree' in string


def test_generated_string_with_revbag(revision_collection):
    serializer = Serializer('text')
    string = ''.join(serializer.list_tiddlers(revision_collection))

    # XXX: Check for presence of ':'. The value of the revision
    # changes based on test ordering.
    assert 'TiddlerOne:' in string
    assert 'TiddlerTwo:' in string
    assert 'TiddlerThree:' in string


def test_generated_html():
    serializer = Serializer('html')
    string = serializer.list_tiddlers(tiddler_collection)
    
    assert '<li><a href="/bags/bagfour/tiddlers/TiddlerOne">TiddlerOne</a></li>' in string


def test_generated_html_with_prefix():
    new_config = config.copy()
    new_config['server_prefix'] = '/salacious'
    environ = {'tiddlyweb.config': new_config}
    
    serializer = Serializer('html', environ)
    string = serializer.list_tiddlers(tiddler_collection)

    assert '<li><a href="/salacious/bags/bagfour/tiddlers/TiddlerOne">TiddlerOne</a></li>' in string


def test_json_to_bag():
    serializer = Serializer('json')
    payload = {
        "policy": {"read": ["user1"], "manage": ["NONE"]},
        "desc": "simply the best"
    }
    json_string = simplejson.dumps(payload)
    
    new_bag = Bag('bagho')
    serializer.object = new_bag
    serializer.from_string(json_string)

    assert new_bag.name == 'bagho'
    assert new_bag.policy.read == ['user1']
    assert new_bag.policy.manage == ['NONE']
    assert new_bag.desc == 'simply the best'


def test_text_list():
    serializer = Serializer('text')
    bags = [Bag(f'bag{i}') for i in range(2)]
    string = ''.join(serializer.list_bags(bags))

    assert 'bag0' in string
    assert 'bag1' in string


def test_html_list():
    serializer = Serializer('html')
    bags = [Bag(f'bag{i}') for i in range(2)]
    string = ''.join(serializer.list_bags(bags))

    assert 'href="bags/bag0' in string
    assert 'href="bags/bag1' in string