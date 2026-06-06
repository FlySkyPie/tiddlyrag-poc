"""Confirm the store knows how to fail to load a module."""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization

from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper


def test_unsupported_class():
    """Ensure an AttributeError is raised when attempting to put an unsupported class type."""
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)

    class Foo:
        pass

    foo = Foo()
    store = StoreFacade(store_helper)

    with pytest.raises(AttributeError):
        store.put(foo)
