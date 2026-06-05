"""
Test turning a tiddler into other forms.
"""

from base64 import b64encode
import simplejson
import pytest

from tiddlyweb.model.tiddler import Tiddler
from ...tiddler.entity import TiddlerEntity
from tiddlyweb.serializer import Serializer
from ..errors import TiddlerFormatError
from tiddlyweb.config import config


EXPECTED_STRING = """creator: test@example.com
created: 
modifier: test@example.com
modified: 200803030303
tags: foobar [[foo bar]]
type: 

Hello, I'm the content.
"""

# cosmic rays have injected noise into this tiddler string
BAD_STRING = """modifiXr: test@example.com
modiFied: 200803030303
tags:foobar [[foo bar]]

Hello, I'm the content.
"""

EXPECTED_JSON_STRING = (
    '{"created": "", "text": "Hello, I\'m the content.", "modifier": '
    '"test@example.com", "modified": "200803030303", "tags": ["foobar", "foo bar"]}'
)


@pytest.fixture
def base_tiddler():
    """Provides a basic populated Tiddler instance."""
    tiddler = TiddlerEntity('test tiddler')
    tiddler.bag = 'snoop'
    tiddler.modifier = 'test@example.com'
    tiddler.tags = ['foobar', 'foo bar']
    tiddler.text = "Hello, I'm the content."
    tiddler.modified = '200803030303'
    return tiddler


def test_generated_txt_string(base_tiddler):
    serializer = Serializer('text')
    serializer.object = base_tiddler
    string = serializer.to_string()

    assert string == EXPECTED_STRING
    assert f'{serializer}' == EXPECTED_STRING


def test_bad_string_raises():
    serializer = Serializer('text')
    serializer.object = TiddlerEntity('foobar')

    with pytest.raises(TiddlerFormatError):
        serializer.from_string(BAD_STRING)


def test_generated_json_string(base_tiddler):
    serializer = Serializer('json', environ={'tiddlyweb.config': config})
    serializer.object = base_tiddler
    string = serializer.to_string()

    info = simplejson.loads(string)

    assert info['title'] == 'test tiddler'
    assert info['text'] == "Hello, I'm the content."
    
    expected_uri = '{}://{}:{}/bags/snoop/tiddlers/test%20tiddler'.format(