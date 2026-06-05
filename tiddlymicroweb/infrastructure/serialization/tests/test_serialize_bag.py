"""
Test turning a bag into other forms.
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
from ...bag.entity import BagEntity
from ...tiddler.entity import TiddlerEntity
from ...collection.tiddlers import TiddlersEntity
from ...wikitext.facade import WikitextFacade
from ...wikitext.helpers.raw import WikitextHelper


bagfour = BagEntity(name="bagfour")

TiddlerOne = TiddlerEntity("TiddlerOne")
TiddlerOne.modifier = "AuthorOne"
TiddlerOne.text = "c tiddler one content"
TiddlerOne.tags = ["tagone", "tagtwo"]

TiddlerTwo = TiddlerEntity("TiddlerTwo")
TiddlerTwo.modifier = "AuthorTwo"
TiddlerTwo.text = "b tiddler two content"

TiddlerThree = TiddlerEntity("TiddlerThree")
TiddlerThree.modifier = "AuthorThree"
TiddlerThree.text = "a tiddler three content"
TiddlerThree.tags = ["tagone", "tagthree"]

tiddlers = [TiddlerOne, TiddlerTwo, TiddlerThree]
tiddler_collection = TiddlersEntity()
for tiddler in tiddlers:
    tiddler.bag = "bagfour"
    tiddler_collection.add(tiddler)


@pytest.fixture
def revision_collection():
    """Fixture to safely handle the temporary state mutation of is_revisions."""
    tiddler_collection.is_revisions = True
    yield tiddler_collection
    tiddler_collection.is_revisions = False


def test_generate_json():
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = JsonSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    bagfour.desc = "a tasty little bag"
    bagfour.policy.manage = ["NONE"]
    serializer.object = bagfour

    string = serializer.to_string()
    data = simplejson.loads(string)

    assert data["policy"]["manage"] == ["NONE"]
    assert data["desc"] == "a tasty little bag"


def test_generated_string():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    string = "".join(serializer.list_tiddlers(tiddler_collection))

    assert "TiddlerOne" in string
    assert "TiddlerTwo" in string
    assert "TiddlerThree" in string


def test_generated_string_with_revbag(revision_collection):
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    string = "".join(serializer.list_tiddlers(revision_collection))

    # XXX: Check for presence of ':'. The value of the revision
    # changes based on test ordering.
    assert "TiddlerOne:" in string
    assert "TiddlerTwo:" in string
    assert "TiddlerThree:" in string


def test_generated_html():
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value = "/bags/bagfour/tiddlers/TiddlerOne"
    helper = HtmlSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    string = serializer.list_tiddlers(tiddler_collection)

    assert (
        '<li><a href="/bags/bagfour/tiddlers/TiddlerOne">TiddlerOne</a></li>' in string
    )


def test_generated_html_with_prefix():
    new_config = {
        "system_plugins": [],
        "twanager_plugins": [],
        "server_store": ["text", {"store_root": "store"}],
        "server_request_filters": [],
        "server_response_filters": [],
        "server_host": {"scheme": "http", "host": "0.0.0.0", "port": "8080"},
        "server_prefix": "",
        "extension_types": {
            "txt": "text/plain",
            "html": "text/html",
            "json": "application/vnd.tiddlyweb+json",
        },
        "serializers": {
            "text/html": ["html", "text/html; charset=UTF-8"],
            "text/plain": ["text", "text/plain; charset=UTF-8"],
            "application/json": ["json", "application/json"],
            "application/vnd.tiddlyweb+json": ["json", "application/json"],
        },
        "default_serializer": "text/html",
        "extractors": ["http_basic", "simple_cookie"],
        "auth_systems": ["cookie_form"],
        "secret": "this should come from a file",
        "urls_map": "tiddlyweb/urls.map",
        "bag_create_policy": "",  # ANY (authenticated user)
        # or ADMIN (role) or '' (all can create)
        "recipe_create_policy": "",  # ANY or ADMIN or ''
        "log_level": "INFO",
        "log_file": "./tiddlyweb.log",
        "css_uri": "",
        "wikitext.default_renderer": "raw",
        "wikitext.type_render_map": {},
        "wsgi_server": "tiddlyweb.web.serve",
        "root_dir": "",
        "special_bag_detectors": [],
        "collections.use_memory": False,
    }
    new_config["server_prefix"] = "/salacious"
    environ = {"tiddlyweb.config": new_config}

    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value = "/salacious/bags/bagfour/tiddlers/TiddlerOne"
    helper = HtmlSerialization(wikitext, url_helper, environ)
    serializer = SerializationFacade(helper, environ)
    string = serializer.list_tiddlers(tiddler_collection)

    assert (
        '<li><a href="/salacious/bags/bagfour/tiddlers/TiddlerOne">TiddlerOne</a></li>'
        in string
    )


def test_json_to_bag():
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = JsonSerialization(wikitext, url_helper)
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
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    bags = [BagEntity(f"bag{i}") for i in range(2)]
    string = "".join(serializer.list_bags(bags))

    assert "bag0" in string
    assert "bag1" in string


def test_html_list():
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = HtmlSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    bags = [BagEntity(f"bag{i}") for i in range(2)]
    string = "".join(serializer.list_bags(bags))

    assert 'href="bags/bag0' in string
    assert 'href="bags/bag1' in string
