"""
Test filtering tiddlers by the filter syntax which is not really
described just yet. Use this as the basis for building the basic
tiddler data store. And the rest of the underneath the web code.
"""

from typing import Any, Iterable, Protocol
from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.filters.select import SelectFilter
from tiddlymicroweb.domain.filters.sort import SortFilter
from tiddlymicroweb.domain.filters.facade import FilterFacade
from tiddlymicroweb.domain.filters.errors import FilterError

from ..tiddler.entity import TiddlerEntity
from ..serialization.facade import SerializationFacade
from ..serialization.helpers.text import TextSerialization
from ..store.facade import StoreFacade
from ..store.helpers.mem_text import MemTextStoreHelper


class FilterHelperCallable(Protocol):
    def __call__(
        self, filter_string: str, tiddlers: list[TiddlerEntity]
    ) -> Iterable[Any]: ...


@pytest.fixture
def tiddlers_list() -> list[TiddlerEntity]:
    """Provides a fresh, deeply copied list of tiddlers with bag attributes configured."""
    TiddlerOne = TiddlerEntity("TiddlerOne")
    TiddlerOne.modifier = "AuthorOne"
    TiddlerOne.text = "c tiddler one content"
    TiddlerOne.tags = ["tagone", "tagtwo"]

    TiddlerTwo = TiddlerEntity("TiddlerTwo")
    TiddlerTwo.modifier = "AuthorTwo"
    TiddlerTwo.text = "b tiddler two content"

    TiddlerThree = TiddlerEntity("TiddlerThree")
    TiddlerThree.modifier = "AuthorThree"
    TiddlerThree.text = "a tiddler three content"
    TiddlerThree.tags = ["tagone", "tagthree"]

    tiddlers = [TiddlerOne, TiddlerTwo, TiddlerThree]
    for tiddler in tiddlers:
        tiddler.bag = tiddler.title
    return tiddlers


@pytest.fixture(scope="module")
def filter_helper() -> FilterHelperCallable:
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    store_helper = MemTextStoreHelper(serializer)
    store = StoreFacade(store_helper)
    select_filter = SelectFilter(store)
    sort_filter = SortFilter(store)
    filter_facade = FilterFacade(select_filter, sort_filter)

    def _filter_helper(filter_string: str, tiddlers: list[TiddlerEntity]):
        """Helper function to parse and execute filters."""
        return filter_facade.recursive_filter(
            filter_facade.parse_for_filters(filter_string)[0],
            tiddlers,
        )

    return _filter_helper


def test_filter_by_title(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Given a title and a list of
    tiddlers (or rather ducks that can title)
    return those that match the title.
    """
    found_tiddlers = list(filter_helper("select=title:TiddlerOne", tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0] == tiddlers_list[0]

    found_tiddlers = list(filter_helper("select=title:TiddlerFive", tiddlers_list))
    assert len(found_tiddlers) == 0


def test_filter_by_since(filter_helper: FilterHelperCallable):
    """
    Get the tiddlers modified since <timespec>.
    """
    tiddler_old = TiddlerEntity("old")
    tiddler_old.modified = "19691009000000"
    tiddler_new = TiddlerEntity("new")
    tiddler_new.modified = "20090401030303"

    found_tiddlers = list(
        filter_helper("select=modified:>20010101010100", [tiddler_old, tiddler_new])
    )
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == "new"

    found_tiddlers = list(
        filter_helper("select=modified:>200101010101", [tiddler_old, tiddler_new])
    )
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == "new"

    found_tiddlers = list(
        filter_helper("select=modified:<200101010101", [tiddler_old, tiddler_new])
    )
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == "old"


def test_filter_by_tag(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Given a tag, find the tiddlers that use that tag.
    """
    found_tiddlers = list(filter_helper("select=tag:tagone", tiddlers_list))
    assert len(found_tiddlers) == 2

    found_tiddlers = list(filter_helper("select=tag:tagoe", tiddlers_list))
    assert len(found_tiddlers) == 0

    found_tiddlers = list(filter_helper("select=tag:tagthree", tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == tiddlers_list[2].title


def test_filter_by_bag(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Given a bag, find the tiddlers that are in that bag.
    """
    found_tiddlers = list(filter_helper("select=bag:TiddlerThree", tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].bag == "TiddlerThree"

    found_tiddlers = list(filter_helper("select=bag:NoHit", tiddlers_list))
    assert len(found_tiddlers) == 0


def test_negate_filter_by_title(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Return those tiddlers which are not of provided title.
    """
    found_tiddlers = list(filter_helper("select=title:!TiddlerOne", tiddlers_list))
    assert len(found_tiddlers) == 2


def test_sort_filter_by_title(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Get some tiddlers by a filter, and then sort them.
    """
    found_tiddlers = filter_helper("sort=title", tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == [
        "TiddlerOne",
        "TiddlerThree",
        "TiddlerTwo",
    ]


def test_sort_filter_by_bogus(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Attempt to sort by a field that does not exist. Get an error.
    """
    with pytest.raises(FilterError):
        filter_helper("sort=monkey", tiddlers_list)


def test_count_filter(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Get some tiddlers by a filter, and then sort them.
    """
    found_tiddlers = filter_helper("limit=2", tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == ["TiddlerOne", "TiddlerTwo"]


def test_compose_filters(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Compose a list of filters and see that they do the right thing.
    """
    found_tiddlers = list(
        filter_helper("select=tag:tagone;select=title:TiddlerThree", tiddlers_list)
    )
    assert len(found_tiddlers) == 1


def test_compose_with_negate_filters(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Compose a list of filters and see that they do the right thing.
    """
    # this is only one because of the title check
    found_tiddlers = list(
        filter_helper("select=tag:!tagtwo;select=title:TiddlerTwo", tiddlers_list)
    )
    assert len(found_tiddlers) == 1


def test_empty_composed_filters(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    found_tiddlers = filter_helper("", tiddlers_list)
    assert list(found_tiddlers) == tiddlers_list


def test_string_to_composed_filter_positive_tag(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    found_tiddlers = list(filter_helper("select=tag:tagone", tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert "TiddlerOne" in titles
    assert "TiddlerThree" in titles


def test_string_to_composed_filter_positive_bag(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    found_tiddlers = list(filter_helper("select=bag:TiddlerThree", tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].bag == "TiddlerThree"
    assert found_tiddlers[0].title == "TiddlerThree"


def test_string_to_composed_filter_negative_title(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    found_tiddlers = list(filter_helper("select=title:!TiddlerOne", tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert "TiddlerThree" in titles
    assert "TiddlerTwo" in titles


def test_string_to_composed_filter_negative_tag(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    found_tiddlers = list(filter_helper("select=tag:!tagthree", tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert "TiddlerOne" in titles
    assert "TiddlerTwo" in titles


def test_string_to_composed_filter_negative_bag(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    found_tiddlers = list(filter_helper("select=bag:!TiddlerThree", tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert "TiddlerOne" in titles
    assert "TiddlerTwo" in titles


def test_string_composed_filter_with_spaces(filter_helper: FilterHelperCallable):
    """
    Test spaces in filter.
    """
    dynamic_tiddlers = []
    for name in ["one", "two", "three"]:
        tiddler = TiddlerEntity("tiddler %s" % name)
        tiddler.text = name
        dynamic_tiddlers.append(tiddler)

    found_tiddlers = list(filter_helper("select=title:tiddler one", dynamic_tiddlers))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == "tiddler one"


def test_string_composed_filter_with_sort(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Test sort composed string filter.
    """
    found_tiddlers = filter_helper("sort=-title", tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == [
        "TiddlerTwo",
        "TiddlerThree",
        "TiddlerOne",
    ]


def test_string_composed_filter_with_count(
    tiddlers_list: list[TiddlerEntity],
    filter_helper: FilterHelperCallable,
):
    """
    Test count composed string filter.
    """
    found_tiddlers = filter_helper("sort=-title;limit=2", tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == [
        "TiddlerTwo",
        "TiddlerThree",
    ]


def test_field_composed_filter(filter_helper: FilterHelperCallable):
    """
    Add a field to a tiddler and then make sure we can filter for it.
    """
    tiddler1 = TiddlerEntity("one")
    tiddler1.fields = {"status": "hot"}
    tiddler2 = TiddlerEntity("two")
    tiddler2.fields = {"status": "cold"}
    tiddler3 = TiddlerEntity("three")

    test_scope = [tiddler1, tiddler2, tiddler3]

    found_tiddlers = filter_helper("select=status:hot", test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ["one"]

    found_tiddlers = filter_helper("select=status:!hot", test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ["two", "three"]

    found_tiddlers = filter_helper("select=status:cold", test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ["two"]

    found_tiddlers = filter_helper("select=barnabas:monkey", test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == []

    found_tiddlers = filter_helper("select=barnabas:!monkey", test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ["one", "two", "three"]
