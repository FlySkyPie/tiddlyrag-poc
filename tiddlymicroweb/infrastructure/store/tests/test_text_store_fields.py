"""
Fields which match tiddler attributes can result
in clobbering those tiddler attributes.
"""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...serialization.errors import TiddlerFormatError
from ...bag.entity import BagEntity
from ...tiddler.entity import TiddlerEntity
from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper


@pytest.fixture(scope="module")
def store_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    return MemTextStoreHelper(serializer)


@pytest.fixture(scope="module")
def store(store_helper):
    return StoreFacade(store_helper)


def test_title_fields(store: StoreFacade):
    store.put(BagEntity("abag"))

    tiddler = TiddlerEntity("one", "abag")
    tiddler.text = "hi"
    tiddler.fields = {"title": "two"}

    assert tiddler.title == "one"
    assert tiddler.fields["title"] == "two"

    with pytest.raises(TiddlerFormatError):
        store.put(tiddler)


def test_unicode_field_keys(store: StoreFacade):
    tiddler = TiddlerEntity("two", "abag")
    tiddler.text = "hi"
    tiddler.fields = {"h\u8976": "two"}

    assert tiddler.fields["h\u8976"] == "two"

    store.put(tiddler)

    tiddler = store.get(TiddlerEntity("two", "abag"))
    assert tiddler.fields["h\u8976"] == "two"
