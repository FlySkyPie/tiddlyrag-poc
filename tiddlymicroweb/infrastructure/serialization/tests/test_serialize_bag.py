"""
Test turning a bag into other forms.
"""

import pytest
import simplejson

from ..facade import SerializationFacade
from ..helpers.html import HtmlSerialization
from ..helpers.json import JsonSerialization
from ..helpers.text import TextSerialization
from ...bag.entity import BagEntity
# from tiddlyweb.config import config

from .fixtures import bagfour, tiddler_collection, reset_textstore

bagfour = BagEntity(name='bagfour')
tiddler_collection = Tiddlers()
for tiddler in tiddlers:
    tiddler.bag = u'bagfour'
    tiddler_collection.add(tiddler)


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
    wikitext: WikitextFacade
    url_helper: UrlHelperInterface
    helper = JsonSerialization()
    serializer = SerializationFacade(helper)
    bagfour.desc = "a tasty little bag"
    bagfour.policy.manage = ["NONE"]
    serializer.object = bagfour

    string = serializer.to_string()
    data = simplejson.loads(string)

    assert data["policy"]["manage"] == ["NONE"]
    assert data["desc"] == "a tasty little bag"


def test_generated_string():
    helper = TextSerialization()
    serializer = SerializationFacade(helper)
    string = "".join(serializer.list_tiddlers(tiddler_collection))

    assert "TiddlerOne" in string
    assert "TiddlerTwo" in string
    assert "TiddlerThree" in string


def test_generated_string_with_revbag(revision_collection):
    helper = TextSerialization()
    serializer = SerializationFacade(helper)
    string = "".join(serializer.list_tiddlers(revision_collection))

    # XXX: Check for presence of ':'. The value of the revision
    # changes based on test ordering.
    assert "TiddlerOne:" in string
    assert "TiddlerTwo:" in string
    assert "TiddlerThree:" in string


def test_generated_html():
    helper = HtmlSerialization()
    serializer = SerializationFacade(helper)
    string = serializer.list_tiddlers(tiddler_collection)

    assert (
        '<li><a href="/bags/bagfour/tiddlers/TiddlerOne">TiddlerOne</a></li>' in string
    )


def test_generated_html_with_prefix():
    new_config = config.copy()
    new_config["server_prefix"] = "/salacious"
    environ = {"tiddlyweb.config": new_config}

    helper = HtmlSerialization()
    serializer = SerializationFacade(helper, environ)
    string = serializer.list_tiddlers(tiddler_collection)

    assert (
        '<li><a href="/salacious/bags/bagfour/tiddlers/TiddlerOne">TiddlerOne</a></li>'
        in string
    )


def test_json_to_bag():
    helper = JsonSerialization()
    serializer = SerializationFacade(helper)
    payload = {
        "policy": {"read": ["user1"], "manage": ["NONE"]},
        "desc": "simply the best",
    }
    json_string = simplejson.dumps(payload)

    new_bag = BagEntity("bagho")
    serializer.object = new_bag
    serializer.from_string(json_string)

    assert new_bag.name == "bagho"
    assert new_bag.policy.read == ["user1"]
    assert new_bag.policy.manage == ["NONE"]
    assert new_bag.desc == "simply the best"


def test_text_list():
    helper = TextSerialization()
    serializer = SerializationFacade(helper)
    bags = [BagEntity(f"bag{i}") for i in range(2)]
    string = "".join(serializer.list_bags(bags))

    assert "bag0" in string
    assert "bag1" in string


def test_html_list():
    helper = HtmlSerialization()
    serializer = SerializationFacade(helper)
    bags = [BagEntity(f"bag{i}") for i in range(2)]
    string = "".join(serializer.list_bags(bags))

    assert 'href="bags/bag0' in string
    assert 'href="bags/bag1' in string
