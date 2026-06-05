"""
Confirm the serializer knows how to fail
to load a module.
"""
from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ..facade import SerializationFacade
from ..helpers.text import TextSerialization


def test_wrong_class():
    class Foo(object):
        pass

    foo = Foo()

    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    serializer.object = foo
    string = "haha"

    with pytest.raises(AttributeError):
        serializer.to_string()
    with pytest.raises(AttributeError):
        serializer.from_string(string)
