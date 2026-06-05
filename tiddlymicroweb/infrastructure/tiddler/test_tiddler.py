"""
Test tiddler, a simple data container for a tiddler.
"""

from datetime import datetime, timezone

from tiddlyweb.model.tiddler import (
    Tiddler,
    current_timestring,
    tags_list_to_string,
    string_to_tags_list,
    timestring_to_datetime,
)

TEST_TIDDLER_TEXT = "Race car drivers\ngo really very fast."


def test_tiddler_create():
    tiddler = Tiddler("hello")

    assert isinstance(tiddler, Tiddler)
    assert f"hello<tiddlyweb.model.tiddler.Tiddler object" in str(tiddler)


def test_tiddler_full_create():
    """Confirm we can populate a tiddler at create time."""
    tiddler = Tiddler("test tiddler")
    tiddler.modifier = "test@example.com"
    tiddler.text = TEST_TIDDLER_TEXT
    tiddler.tags = ["foo", "bar"]
    tiddler.bag = "bagone"

    assert isinstance(tiddler, Tiddler)
    assert tiddler.title == "test tiddler"
    assert tiddler.modifier == "test@example.com"
    assert tiddler.text == TEST_TIDDLER_TEXT
    assert tiddler.tags == ["foo", "bar"]
    assert tiddler.bag == "bagone"
    assert tiddler.revision is None
    assert tiddler.creator == "test@example.com"


def test_tiddler_revision_create():
    """Confirm that when we set revision in a new Tiddler, we are able to retrieve that attribute."""
    tiddler = Tiddler("test tiddler r")
    tiddler.text = "revision test"
    tiddler.revision = 5

    assert isinstance(tiddler, Tiddler)
    assert tiddler.revision == 5


def test_current_timestring():
    """Confirm timestring has desired format and is at least in the ballpark of now."""
    current_time = datetime.now(timezone.utc)
    year = current_time.year
    month = current_time.month
    timestring = current_timestring()

    assert len(timestring) == 14
    assert timestring.startswith(f"{year}{month:02d}")


def test_tags_list_to_string():
    """Confirm that tags format as TiddlyWiki likes them."""
    tags = ["alpha", "beta", "Gamma Fire", "troll"]

    output = tags_list_to_string(tags)

    assert output == "alpha beta [[Gamma Fire]] troll"
    assert sorted(string_to_tags_list(output)) == sorted(tags)


def test_timestring_to_datetime():
    """Confirm a timestring becomes the expected datetime object."""
    timestring = "20130711154400"
    date_object = timestring_to_datetime(timestring)

    assert date_object.year == 2013
    assert date_object.month == 7
    assert date_object.day == 11
    assert date_object.hour == 15
    assert date_object.minute == 44
    assert date_object.second == 0