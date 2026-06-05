"""Confirm the store knows how to fail to load a module."""

import pytest

from tiddlyweb.config import config
from tiddlyweb.store import Store

from .fixtures import get_store


def test_module_load_fail():
    """Ensure an ImportError is raised when a non-existent store module is requested."""
    with pytest.raises(ImportError):
        Store("notexiststore")


def test_unsupported_class():
    """Ensure an AttributeError is raised when attempting to put an unsupported class type."""
    class Foo:
        pass

    foo = Foo()
    store = get_store(config)
    
    with pytest.raises(AttributeError):
        store.put(foo)