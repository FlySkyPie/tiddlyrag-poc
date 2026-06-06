"""
Tests on select style filters.
"""

from unittest.mock import MagicMock, PropertyMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.filters.select import SelectFilter

from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper


def has_year(tiddler, attribute, value):
    """Custom attribute selector that checks if modified starts with value."""
    return tiddler.modified.startswith(value)


@pytest.fixture(scope="module")
def select_filter():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)
    select_filter_instance = SelectFilter(store)

    # Register a custom 'year' attribute selector for tiddlers.
    # ATTRIBUTE_SELECTOR is a @property (no setter), so we use PropertyMock.
    selector_dict = dict(select_filter_instance.ATTRIBUTE_SELECTOR)
    selector_dict["year"] = has_year
    mock_property = PropertyMock(return_value=selector_dict)
    type(select_filter_instance).ATTRIBUTE_SELECTOR = mock_property

    return select_filter_instance


@pytest.fixture
def tiddlers():
    """Provides a fresh list of tiddlers with varied attributes."""
    tiddlers_list = []
    tags = ["foo", "bar", "foo", "baz"]
    dates = ["200905090011", "20090509000000", "2008", "2007"]
    titles = ["1", "c", "a", "b"]
    for i, title in enumerate(titles):
        tiddler = TiddlerEntity(title)
        tiddler.tags.append(tags[i])
        tiddler.modified = dates[i]
        tiddler.fields["index"] = str(i)
        tiddler.bag = title
        tiddlers_list.append(tiddler)
    return tiddlers_list


def test_simple_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_by_attribute("tag", "foo", tiddlers)
    )

    assert ["1", "a"] == [t.title for t in selected_tiddlers]


def test_negate_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_by_attribute("tag", "foo", tiddlers, negate=True)
    )
    assert ["c", "b"] == [t.title for t in selected_tiddlers]


def test_simple_sorted_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_relative_attribute("title", "c", tiddlers, lesser=True)
    )
    assert ["1", "a", "b"] == [t.title for t in selected_tiddlers]


def test_relative_missing_args(select_filter, tiddlers):
    """If we forget to set lesser or greater, then we want it all."""
    selected_tiddlers = list(
        select_filter.select_relative_attribute("title", "c", tiddlers)
    )
    assert ["1", "c", "a", "b"] == [t.title for t in selected_tiddlers]


def test_sorted_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_relative_attribute("modified", "2009", tiddlers, greater=True)
    )
    assert ["1", "c"] == [t.title for t in selected_tiddlers]


def test_custom_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_by_attribute("year", "2009", tiddlers)
    )
    assert ["1", "c"] == [t.title for t in selected_tiddlers]
    selected_tiddlers = list(
        select_filter.select_by_attribute("year", "2000", tiddlers)
    )
    assert [] == [t.title for t in selected_tiddlers]
    selected_tiddlers = list(
        select_filter.select_by_attribute("year", "2009", tiddlers, negate=True)
    )
    assert ["a", "b"] == [t.title for t in selected_tiddlers]


def test_field_exists_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_by_attribute("field", "index", tiddlers)
    )
    assert ["1", "c", "a", "b"] == [t.title for t in selected_tiddlers]


def test_field_not_exists_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_by_attribute("field", "barney", tiddlers, negate=True)
    )
    results = [t.title for t in selected_tiddlers]
    assert ["1", "c", "a", "b"] == results


def test_field_not_exists_empty_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_by_attribute("field", "index", tiddlers, negate=True)
    )
    assert [] == [t.title for t in selected_tiddlers]


def test_sorted_field_select(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_relative_attribute("index", "2", tiddlers, greater=True)
    )
    assert ["b"] == [t.title for t in selected_tiddlers]


def test_sorted_field_select_no_exist(select_filter, tiddlers):
    selected_tiddlers = list(
        select_filter.select_relative_attribute("indix", "2", tiddlers, greater=True)
    )
    assert [] == [t.title for t in selected_tiddlers]
