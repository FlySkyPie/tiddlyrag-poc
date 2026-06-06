"""
Test extended fields on tiddlers.
Some tiddlers have additional fields what we don't
know about ahead of time, but we'd like to handle.
Most straightforward things to do here seems to be
to do what TiddlyWiki does: have a fields field.
"""

from unittest.mock import MagicMock
import simplejson
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.protocols.url_helper import UrlHelperInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...serialization.helpers.json import JsonSerialization
from ...serialization.helpers.html import HtmlSerialization
from ...bag.entity import BagEntity
from ...tiddler.entity import TiddlerEntity
from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper
from ...wikitext.facade import WikitextFacade
from ...wikitext.helpers.raw import WikitextHelper


@pytest.fixture(scope="module")
def store_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    return MemTextStoreHelper(serializer)


@pytest.fixture(scope="module")
def store(store_helper):
    return StoreFacade(store_helper)


def test_tiddler_has_fields():
    tiddler = TiddlerEntity('feebles')
    assert hasattr(tiddler, 'fields')


def test_tiddler_fields_dict():
    tiddler = TiddlerEntity('feebles')
    assert type(tiddler.fields) == dict


def test_tiddler_fields_contains_stuff():
    tiddler = TiddlerEntity('feebles')
    tiddler.fields = {'this': 'is cool', 'so': 'is that'}
    assert tiddler.fields['this'] == 'is cool'
    assert tiddler.fields['so'] == 'is that'


def test_tiddler_fields_are_stored(store: StoreFacade):
    bag = BagEntity('bag0')
    store.put(bag)
    tiddler = TiddlerEntity('feebles', bag='bag0')
    tiddler.fields = {'field1': 'value1', 'field2': 'value2'}
    store.put(tiddler)

    tiddler_second = TiddlerEntity('feebles', bag='bag0')
    tiddler_second = store.get(tiddler_second)
    assert tiddler_second.fields['field1'] == 'value1'
    assert tiddler_second.fields['field2'] == 'value2'


def test_tiddler_fields_ignore_server(store: StoreFacade):
    bag = BagEntity('bag0')
    store.put(bag)
    tiddler = TiddlerEntity('server\nimpostor', bag='bag0')
    tiddler.tags = ['foo\nbar']
    tiddler.fields = {
        'field1': 'value1\nafterlinefeed',
        'server.host': 'value1',
        'server.type': 'value2',
    }
    store.put(tiddler)

    tiddler_second = TiddlerEntity('server\nimpostor', bag='bag0')
    tiddler_second = store.get(tiddler_second)
    assert tiddler_second.fields['field1'] == 'value1\nafterlinefeed'
    assert 'server.host' not in tiddler_second.fields.keys()
    assert 'server.type' not in tiddler_second.fields.keys()


def test_tiddler_fields_as_text(store: StoreFacade):
    bag = BagEntity('bag0')
    store.put(bag)
    tiddler = TiddlerEntity('feebles', bag='bag0')
    tiddler.fields = {'field1': 'value1', 'field2': 'value2'}
    store.put(tiddler)

    tiddler = TiddlerEntity('feebles', bag='bag0')
    tiddler = store.get(tiddler)

    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    serializer.object = tiddler
    text_of_tiddler = serializer.to_string()

    assert 'field1: value1\n' in text_of_tiddler
    assert 'field2: value2\n' in text_of_tiddler


def test_tiddler_fields_as_json(store: StoreFacade):
    bag = BagEntity('bag0')
    store.put(bag)
    tiddler = TiddlerEntity('feebles', bag='bag0')
    tiddler.fields = {'field1': 'value1', 'field2': 'value2'}
    store.put(tiddler)

    tiddler = TiddlerEntity('feebles', bag='bag0')
    tiddler = store.get(tiddler)

    wikitext = WikitextFacade(WikitextHelper())
    
    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value = ""

    helper = JsonSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    serializer.object = tiddler
    json_string = serializer.to_string()

    tiddler_info = simplejson.loads(json_string)
    assert tiddler_info['fields']['field1'] == 'value1'
    assert tiddler_info['fields']['field2'] == 'value2'
    assert tiddler_info['bag'] == 'bag0'

    tiddler = TiddlerEntity('new feebles', bag='bag0')
    serializer.object = tiddler
    serializer.from_string(json_string)

    assert tiddler.fields['field1'] == 'value1'
    assert tiddler.fields['field2'] == 'value2'
    assert tiddler.bag == 'bag0'


def test_tiddler_fields_as_html(store: StoreFacade):
    bag = BagEntity('bag0')
    store.put(bag)
    tiddler = TiddlerEntity('feebles', bag='bag0')
    tiddler.fields = {'field1': 'value1', 'field2': 'value2'}
    store.put(tiddler)

    tiddler = TiddlerEntity('feebles', bag='bag0')
    tiddler = store.get(tiddler)

    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = HtmlSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    serializer.object = tiddler
    wiki_string = serializer.to_string()

    assert 'field1="value1"' in wiki_string
    assert 'field2="value2"' in wiki_string
    assert 'title="feebles"' in wiki_string
