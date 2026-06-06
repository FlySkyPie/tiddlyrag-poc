"""
Test the abilities of the limit filter.
This is not about query parsing, but rather
handling once we have the filter.
"""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.filters.select import SelectFilter
from tiddlymicroweb.domain.filters.sort import SortFilter
from tiddlymicroweb.domain.filters.limit import LimitFilter
from tiddlymicroweb.domain.filters.facade import FilterFacade
from tiddlymicroweb.domain.filters.errors import FilterError

from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper


@pytest.fixture(scope="module")
def filter_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)
    select_filter = SelectFilter(store)
    sort_filter = SortFilter(store)
    filter_facade = FilterFacade(select_filter, sort_filter)

    def _filter_helper(filter_string, tiddlers):
        """Helper function to parse and execute filters."""
        return filter_facade.recursive_filter(
            filter_facade.parse_for_filters(filter_string)[0],
            tiddlers,
        )

    return _filter_helper


@pytest.fixture
def tiddlers():
    return [
        TiddlerEntity("1"),
        TiddlerEntity("c"),
        TiddlerEntity("a"),
        TiddlerEntity("b"),
    ]


def test_simple_limit(tiddlers):
    limited_tiddlers = LimitFilter.limit(tiddlers, count=2)

    assert ["1", "c"] == [tiddler.title for tiddler in limited_tiddlers]


def test_ranged_limit(tiddlers):
    limited_tiddlers = LimitFilter.limit(tiddlers, index=1, count=2)

    assert ["c", "a"] == [tiddler.title for tiddler in limited_tiddlers]


def test_negative_limit(tiddlers):
    with pytest.raises(ValueError):
        LimitFilter.limit(tiddlers, index=-1, count=2)


def test_exception(tiddlers, filter_helper):
    with pytest.raises(FilterError):
        filter_helper("limit=-1,2", tiddlers)
