"""Tests on sort style filters."""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.filters.sort import SortFilter

from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper


@pytest.fixture(scope="module")
def sort_filter():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)
    sort_filter_instance = SortFilter(store)

    # Register a custom 'count' sort key function for tiddlers.
    sort_filter_instance.ATTRIBUTE_SORT_KEY["count"] = int

    return sort_filter_instance


@pytest.fixture
def tiddlers():
    """Provides a fresh list of tiddlers with varied attributes."""
    tiddlers_list = []
    numbs = [5, 24, 13, 8]
    dates = ["200905090011", "20090509000000", "2008", "2007"]
    titles = ["1", "c", "a", "b"]
    for i, title in enumerate(titles):
        tiddler = TiddlerEntity(title)
        tiddler.fields["count"] = str(numbs[i])
        tiddler.modified = dates[i]
        tiddlers_list.append(tiddler)
    return tiddlers_list


def test_simple_sort(sort_filter, tiddlers):
    sorted_tiddlers = list(sort_filter.sort_by_attribute("title", tiddlers))
    assert ["1", "a", "b", "c"] == [t.title for t in sorted_tiddlers]


def test_reverse_sort(sort_filter, tiddlers):
    sorted_tiddlers = list(
        sort_filter.sort_by_attribute("title", tiddlers, reverse=True)
    )
    assert ["c", "b", "a", "1"] == [t.title for t in sorted_tiddlers]


def test_count_sort(sort_filter, tiddlers):
    sorted_tiddlers = list(sort_filter.sort_by_attribute("count", tiddlers))
    assert ["5", "8", "13", "24"] == [
        t.fields["count"] for t in sorted_tiddlers
    ]


def test_modified_sort(sort_filter, tiddlers):
    sorted_tiddlers = list(sort_filter.sort_by_attribute("modified", tiddlers))
    assert ["2007", "2008", "20090509000000", "200905090011"] == [
        t.modified for t in sorted_tiddlers
    ]


def test_modifier_sort(sort_filter, tiddlers):
    with pytest.raises(AttributeError):
        list(sort_filter.sort_by_attribute("blam", tiddlers, reverse=True))
