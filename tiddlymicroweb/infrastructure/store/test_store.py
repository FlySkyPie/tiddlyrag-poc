"""Confirm the store knows how to fail to load a module."""

import pytest

from .sotre_facade import StoreFacade


def test_unsupported_class():
    """Ensure an AttributeError is raised when attempting to put an unsupported class type."""

    class Foo:
        pass

    foo = Foo()
    store = StoreFacade()

    with pytest.raises(AttributeError):
        store.put(foo)
