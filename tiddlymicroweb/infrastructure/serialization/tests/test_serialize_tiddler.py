"""
Test turning a tiddler into other forms.
"""

from base64 import b64encode
from unittest.mock import MagicMock
import simplejson
import pytest

from ...tiddler.entity import TiddlerEntity
from ..facade import SerializationFacade
from ..helpers.html import HtmlSerialization
from ..helpers.json import JsonSerialization
from ..helpers.text import TextSerialization
from ..errors import TiddlerFormatError
from ...wikitext.facade import WikitextFacade
from ...wikitext.helpers.raw import WikitextHelper
from tiddlymicroweb.domain.protocols.url_helper import UrlHelperInterface
from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface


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


config = new_config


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
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    serializer.object = base_tiddler
    string = serializer.to_string()

    assert string == EXPECTED_STRING
    assert f'{serializer}' == EXPECTED_STRING


def test_bad_string_raises():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    serializer.object = TiddlerEntity('foobar')

    with pytest.raises(TiddlerFormatError):
        serializer.from_string(BAD_STRING)


def test_generated_json_string(base_tiddler):
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value = 'http://0.0.0.0:8080/bags/snoop/tiddlers/test%20tiddler'
    helper = JsonSerialization(wikitext, url_helper, environ={'tiddlyweb.config': config})
    serializer = SerializationFacade(helper)
    serializer.object = base_tiddler
    string = serializer.to_string()

    info = simplejson.loads(string)

    assert info['title'] == 'test tiddler'
    assert info['text'] == "Hello, I'm the content."
    
    expected_uri = '{}://{}:{}/bags/snoop/tiddlers/test%20tiddler'.format(
        config['server_host']['scheme'],
        config['server_host']['host'],
        config['server_host']['port']
    )
    assert info['uri'] == expected_uri


def test_tiddler_from_json():
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = JsonSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    serializer.object = TiddlerEntity('test tiddler')
    serializer.from_string(EXPECTED_JSON_STRING)

    assert serializer.object.title == 'test tiddler'
    assert serializer.object.text == "Hello, I'm the content."


def test_tiddler_html_encode():
    tiddler = TiddlerEntity('jeremy found a bug')
    tiddler.bag = 'foo'
    tiddler.text = '"Hello." I\'m > than 5 & < you.'
    
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = HtmlSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    serializer.object = tiddler
    string = serializer.to_string()

    assert '"Hello." I\'m &gt; than 5 &amp; &lt; you.' in string


def test_html_attribute_escape():
    tiddler = TiddlerEntity('escape "double" quotes & &amp; in <tiddler> field values')
    tiddler.bag = 'foo "bar" baz'
    tiddler.modifier = 'Chris "sensei" Dent'
    tiddler.tags = ["foo", 'xxx "yyy" zzz']
    tiddler.fields["custom"] = "lorem 'ipsum' dolor \"sit\" amet"
    tiddler.text = ''
    
    wikitext = WikitextFacade(WikitextHelper())
    url_helper = MagicMock(spec=UrlHelperInterface)
    helper = HtmlSerialization(wikitext, url_helper)
    serializer = SerializationFacade(helper)
    serializer.object = tiddler
    string = serializer.to_string()

    assert 'title="escape &quot;double&quot; quotes &amp; &amp;amp; in &lt;tiddler&gt; field values"' in string
    assert 'modifier="Chris &quot;sensei&quot; Dent"' in string
    assert 'tags="foo [[xxx &quot;yyy&quot; zzz]]"' in string
    assert 'custom="lorem ' in string and '&quot;sit&quot; amet"' in string


def test_tiddler_json_base64(tmp_path):
    # Setup: Create a temporary file instead of relying on local relative paths
    image_file = tmp_path / "peermore.png"
    bininfo = b"fake_png_bytes_here"
    image_file.write_bytes(bininfo)

    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value='http://0.0.0.0:8080/bags/foo/tiddlers/binarytiddler'

    wikitext = WikitextFacade(WikitextHelper())
    helper = JsonSerialization(wikitext, url_helper, environ={'tiddlyweb.config': config})
    serializer = SerializationFacade(helper)
    tiddler = TiddlerEntity('binarytiddler')
    tiddler.bag = 'foo'
    tiddler.text = image_file.read_bytes()
    tiddler.type = 'image/png'
    
    serializer.object = tiddler
    string = serializer.to_string()
    info = simplejson.loads(string)
    
    b64expected = b64encode(bininfo).decode('utf-8')
    assert info['text'] == b64expected

    tiddler = serializer.from_string(string)
    assert tiddler.text == bininfo

    info['text'] = '..badbinary..'
    string = simplejson.dumps(info)
    with pytest.raises(TiddlerFormatError):
        serializer.from_string(string)


def test_tiddler_json_render():
    environ = {
        'tiddlyweb.query': {'render': [1]},
        'tiddlyweb.config': config
    }
    wikitext = WikitextFacade(WikitextHelper())

    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value='http://0.0.0.0:8080/snoop/foo/tiddlers/htmltest'

    helper = JsonSerialization(wikitext, url_helper, environ=environ)
    serializer = SerializationFacade(helper)
    tiddler = TiddlerEntity('htmltest')
    tiddler.text = '!Hi\n//you//'
    tiddler.bag = 'snoop'
    serializer.object = tiddler

    output = serializer.to_string()
    info = simplejson.loads(output)
    
    assert info['render'] == '<pre>\n!Hi\n//you//</pre>\n'
    assert info['text'] == '!Hi\n//you//'


def test_tiddler_json_render_skinny():
    environ = {
        'tiddlyweb.query': {'render': ['1'], 'fat': ['0']},
        'tiddlyweb.config': config
    }
    wikitext = WikitextFacade(WikitextHelper())

    url_helper = MagicMock(spec=UrlHelperInterface)
    url_helper.tiddler_url.return_value='http://0.0.0.0:8080/snoop/foo/tiddlers/htmltest'

    helper = JsonSerialization(wikitext, url_helper, environ=environ)
    serializer = SerializationFacade(helper)
    tiddler = TiddlerEntity('htmltest')
    tiddler.bag = 'snoop'
    tiddler.text = '!Hi\n//you//'
    serializer.object = tiddler

    output = serializer.to_string()
    info = simplejson.loads(output)
    
    assert info['render'] == '<pre>\n!Hi\n//you//</pre>\n'
    with pytest.raises(KeyError):
        _ = info['text']


def test_tiddler_no_text():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    serializer.object = TiddlerEntity('hello')
    
    _, body = serializer.to_string().split('\n\n')
    assert 'None' not in body