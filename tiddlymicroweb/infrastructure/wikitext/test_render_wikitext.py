import pytest

from .facade import WikitextFacade
from .helpers.raw import WikitextHelper
from ..tiddler.entity import TiddlerEntity


@pytest.fixture(scope="module")
def facade():
    helper = WikitextHelper()
    return WikitextFacade(helper)


def test_render_wikitext_plain(facade: WikitextFacade):
    tiddler = TiddlerEntity("foo")
    tiddler.text = "!Hello"
    text = facade.render_wikitext(tiddler)
    assert "<h1" not in text
    assert "<pre>" in text


def test_render_no_config(facade: WikitextFacade):
    tiddler = TiddlerEntity("foo")
    tiddler.text = "!Hello"
    text = facade.render_wikitext(tiddler)
    assert "<pre>" in text
    assert "!Hello" in text


def test_renderer_type_not_found_does_raw(facade: WikitextFacade):
    tiddler = TiddlerEntity("foo")
    tiddler.text = "!Hello"
    tiddler.type = "fake/type"
    text = facade.render_wikitext(tiddler)
    assert "!Hello" in text
