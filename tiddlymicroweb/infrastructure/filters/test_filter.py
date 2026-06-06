"""
Test filtering tiddlers by the filter syntax which is not really
described just yet. Use this as the basis for building the basic
tiddler data store. And the rest of the underneath the web code.
"""

import copy
import pytest

from tiddlyweb.filters import FilterError, parse_for_filters, recursive_filter
from tiddlyweb.model.tiddler import Tiddler

# Import the base fixtures from the local module
from .fixtures import tiddlers as base_tiddlers


@pytest.fixture
def tiddlers_list():
    """Provides a fresh, deeply copied list of tiddlers with bag attributes configured."""
    copied_tiddlers = copy.deepcopy(base_tiddlers)
    for tiddler in copied_tiddlers:
        tiddler.bag = tiddler.title
    return copied_tiddlers


def filter_helper(filter_string, tiddlers):
    """Helper function to parse and execute filters."""
    return recursive_filter(parse_for_filters(filter_string)[0], tiddlers)


def test_filter_by_title(tiddlers_list):
    """
    Given a title and a list of
    tiddlers (or rather ducks that can title)
    return those that match the title.
    """
    found_tiddlers = list(filter_helper('select=title:TiddlerOne', tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0] == tiddlers_list[0]

    found_tiddlers = list(filter_helper('select=title:TiddlerFive', tiddlers_list))
    assert len(found_tiddlers) == 0


def test_filter_by_since():
    """
    Get the tiddlers modified since <timespec>.
    """
    tiddler_old = Tiddler('old')
    tiddler_old.modified = '19691009000000'
    tiddler_new = Tiddler('new')
    tiddler_new.modified = '20090401030303'
    
    found_tiddlers = list(filter_helper('select=modified:>20010101010100', [tiddler_old, tiddler_new]))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == 'new'

    found_tiddlers = list(filter_helper('select=modified:>200101010101', [tiddler_old, tiddler_new]))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == 'new'

    found_tiddlers = list(filter_helper('select=modified:<200101010101', [tiddler_old, tiddler_new]))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == 'old'


def test_filter_by_tag(tiddlers_list):
    """
    Given a tag, find the tiddlers that use that tag.
    """
    found_tiddlers = list(filter_helper('select=tag:tagone', tiddlers_list))
    assert len(found_tiddlers) == 2

    found_tiddlers = list(filter_helper('select=tag:tagoe', tiddlers_list))
    assert len(found_tiddlers) == 0

    found_tiddlers = list(filter_helper('select=tag:tagthree', tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == tiddlers_list[2].title


def test_filter_by_bag(tiddlers_list):
    """
    Given a bag, find the tiddlers that are in that bag.
    """
    found_tiddlers = list(filter_helper('select=bag:TiddlerThree', tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].bag == 'TiddlerThree'

    found_tiddlers = list(filter_helper('select=bag:NoHit', tiddlers_list))
    assert len(found_tiddlers) == 0


def test_negate_filter_by_title(tiddlers_list):
    """
    Return those tiddlers which are not of provided title.
    """
    found_tiddlers = list(filter_helper('select=title:!TiddlerOne', tiddlers_list))
    assert len(found_tiddlers) == 2


def test_sort_filter_by_title(tiddlers_list):
    """
    Get some tiddlers by a filter, and then sort them.
    """
    found_tiddlers = filter_helper('sort=title', tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == [
        'TiddlerOne', 'TiddlerThree', 'TiddlerTwo'
    ]


def test_sort_filter_by_bogus(tiddlers_list):
    """
    Attempt to sort by a field that does not exist. Get an error.
    """
    with pytest.raises(FilterError):
        filter_helper("sort=monkey", tiddlers_list)


def test_count_filter(tiddlers_list):
    """
    Get some tiddlers by a filter, and then sort them.
    """
    found_tiddlers = filter_helper('limit=2', tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == [
        'TiddlerOne', 'TiddlerTwo'
    ]


def test_compose_filters(tiddlers_list):
    """
    Compose a list of filters and see that they do the right thing.
    """
    found_tiddlers = list(
        filter_helper('select=tag:tagone;select=title:TiddlerThree', tiddlers_list)
    )
    assert len(found_tiddlers) == 1


def test_compose_with_negate_filters(tiddlers_list):
    """
    Compose a list of filters and see that they do the right thing.
    """
    # this is only one because of the title check
    found_tiddlers = list(
        filter_helper('select=tag:!tagtwo;select=title:TiddlerTwo', tiddlers_list)
    )
    assert len(found_tiddlers) == 1


def test_empty_composed_filters(tiddlers_list):
    found_tiddlers = filter_helper('', tiddlers_list)
    assert list(found_tiddlers) == tiddlers_list


def test_string_to_composed_filter_positive_tag(tiddlers_list):
    found_tiddlers = list(filter_helper('select=tag:tagone', tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert 'TiddlerOne' in titles
    assert 'TiddlerThree' in titles


def test_string_to_composed_filter_positive_bag(tiddlers_list):
    found_tiddlers = list(filter_helper('select=bag:TiddlerThree', tiddlers_list))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].bag == 'TiddlerThree'
    assert found_tiddlers[0].title == 'TiddlerThree'


def test_string_to_composed_filter_negative_title(tiddlers_list):
    found_tiddlers = list(filter_helper('select=title:!TiddlerOne', tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert 'TiddlerThree' in titles
    assert 'TiddlerTwo' in titles


def test_string_to_composed_filter_negative_tag(tiddlers_list):
    found_tiddlers = list(filter_helper('select=tag:!tagthree', tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert 'TiddlerOne' in titles
    assert 'TiddlerTwo' in titles


def test_string_to_composed_filter_negative_bag(tiddlers_list):
    found_tiddlers = list(filter_helper('select=bag:!TiddlerThree', tiddlers_list))
    assert len(found_tiddlers) == 2
    titles = [tiddler.title for tiddler in found_tiddlers]
    assert 'TiddlerOne' in titles
    assert 'TiddlerTwo' in titles


def test_string_composed_filter_with_spaces():
    """
    Test spaces in filter.
    """
    dynamic_tiddlers = []
    for name in ['one', 'two', 'three']:
        tiddler = Tiddler('tiddler %s' % name)
        tiddler.text = name
        dynamic_tiddlers.append(tiddler)

    found_tiddlers = list(filter_helper('select=title:tiddler one', dynamic_tiddlers))
    assert len(found_tiddlers) == 1
    assert found_tiddlers[0].title == 'tiddler one'


def test_string_composed_filter_with_sort(tiddlers_list):
    """
    Test sort composed string filter.
    """
    found_tiddlers = filter_helper('sort=-title', tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == [
        'TiddlerTwo', 'TiddlerThree', 'TiddlerOne'
    ]


def test_string_composed_filter_with_count(tiddlers_list):
    """
    Test count composed string filter.
    """
    found_tiddlers = filter_helper('sort=-title;limit=2', tiddlers_list)
    assert [tiddler.title for tiddler in found_tiddlers] == [
        'TiddlerTwo', 'TiddlerThree'
    ]


def test_field_composed_filter():
    """
    Add a field to a tiddler and then make sure we can filter for it.
    """
    tiddler1 = Tiddler('one')
    tiddler1.fields = {'status': 'hot'}
    tiddler2 = Tiddler('two')
    tiddler2.fields = {'status': 'cold'}
    tiddler3 = Tiddler('three')

    test_scope = [tiddler1, tiddler2, tiddler3]

    found_tiddlers = filter_helper('select=status:hot', test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ['one']

    found_tiddlers = filter_helper('select=status:!hot', test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ['two', 'three']

    found_tiddlers = filter_helper('select=status:cold', test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ['two']

    found_tiddlers = filter_helper('select=barnabas:monkey', test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == []

    found_tiddlers = filter_helper('select=barnabas:!monkey', test_scope)
    assert [tiddler.title for tiddler in found_tiddlers] == ['one', 'two', 'three']