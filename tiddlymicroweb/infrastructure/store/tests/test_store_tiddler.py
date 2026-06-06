"""
Exploratory testing for storing tiddlers.

Prequisites:

    * We know which bag this tiddler belongs to.
    * We've already established authorization to write.

"""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...bag.entity import BagEntity
from ...tiddler.entity import TiddlerEntity
from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper
from ..errors import NoBagError, NoTiddlerError


@pytest.fixture(scope="module")
def store_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    return MemTextStoreHelper(serializer)


@pytest.fixture(scope="module")
def store(store_helper):
    return StoreFacade(store_helper)


@pytest.fixture(scope="module")
def bagone():
    return BagEntity(name="bagone")


def test_simple_put(
    store: StoreFacade, store_helper: MemTextStoreHelper, bagone: BagEntity
):
    """
    put a tiddler to disk and make sure it is there.
    """
    # Ensure the bag exists in the store
    store.put(bagone)

    tiddler = TiddlerEntity("TiddlerOne")
    tiddler.bag = bagone.name
    tiddler.text = "c tiddler one content"
    tiddler.tags = ["tagone", "tagtwo", "tag five"]
    tiddler.modified = "200803030303"
    tiddler.modifier = "AuthorOne"
    store.put(tiddler)

    # Verify the revision directory exists in the in-memory store
    expected_dir = "/store/bags/bagone/tiddlers/TiddlerOne"
    assert store_helper.mem_fs.exists(expected_dir)

    revisions = store_helper.list_tiddler_revisions(tiddler)
    assert len(revisions) == 1
    assert revisions[0] == 1


def test_simple_get(store: StoreFacade, bagone: BagEntity):
    """
    get a tiddler that had been stored
    """
    stored_tiddler = TiddlerEntity("TiddlerOne")
    stored_tiddler.bag = "bagone"
    stored_tiddler = store.get(stored_tiddler)

    assert stored_tiddler.title == "TiddlerOne"
    assert stored_tiddler.bag == "bagone"
    assert stored_tiddler.text == "c tiddler one content"

    assert sorted(stored_tiddler.tags) == sorted(["tag five", "tagone", "tagtwo"])


def test_get_revision(store: StoreFacade, bagone: BagEntity):
    """
    Test we are able to retrieve a particular revision.
    """
    tiddler = TiddlerEntity("RevisionTiddler")
    tiddler.bag = bagone.name
    tiddler.text = "how now 1"
    store.put(tiddler)
    tiddler.text = "how now 2"
    store.put(tiddler)
    tiddler.text = "how now 3"
    store.put(tiddler)

    tiddler = TiddlerEntity("RevisionTiddler", "bagone")
    tiddler = store.get(tiddler)

    assert tiddler.text == "how now 3"
    assert tiddler.revision == 3

    tiddler = TiddlerEntity("RevisionTiddler", "bagone")
    tiddler.revision = 2
    tiddler = store.get(tiddler)

    assert tiddler.text == "how now 2"
    assert tiddler.revision == 2

    revisions = store.list_tiddler_revisions(tiddler)
    assert len(revisions) == 3
    assert revisions[0] == 3


def test_delete(store: StoreFacade, store_helper: MemTextStoreHelper):
    """
    Delete a tiddler and verify it is removed.
    """
    bag = BagEntity("deleteme")
    store.put(bag)

    tiddler = TiddlerEntity("RevisionTiddler", "bagone")
    # Ensure the tiddler exists (created by test_get_revision)
    tiddler = store.get(tiddler)

    bag_tiddlers = list(store.list_bag_tiddlers(bag))
    assert len(bag_tiddlers) == 0

    # Delete tiddler from bagone
    delete_target = TiddlerEntity("RevisionTiddler", "bagone")
    store.delete(delete_target)

    # Verify it's gone
    expected_dir = "/store/bags/bagone/tiddlers/RevisionTiddler"
    assert not store_helper.mem_fs.exists(expected_dir)


def test_failed_delete_not_there(store: StoreFacade):
    """
    Ensure expected exception when deleting a non-existent tiddler.
    """
    tiddler = TiddlerEntity("RevisionTiddler", "bagone")
    # Delete any remaining instance (in case previous test was skipped)
    try:
        store.delete(tiddler)
    except NoTiddlerError:
        pass
    with pytest.raises(NoTiddlerError):
        store.delete(tiddler)


def test_put_with_slash(store: StoreFacade, bagone: BagEntity):
    """
    Store and retrieve a tiddler whose title contains a slash character.
    The slash is percent-encoded in the filesystem path.
    """
    tiddler1 = TiddlerEntity("He is 5 and 1/2", "bagone")
    store.put(tiddler1)

    tiddler2 = TiddlerEntity("He is 5 and 1/2", "bagone")
    tiddler2 = store.get(tiddler2)
    assert tiddler1.title == tiddler2.title


def test_put_no_bag(store: StoreFacade):
    """
    Putting a tiddler without a bag should raise NoBagError.
    """
    tiddler = TiddlerEntity("hi")
    with pytest.raises(NoBagError):
        store.put(tiddler)


def test_bad_filename(store: StoreFacade, bagone: BagEntity):
    """
    If there is ../ in the tiddler name, the store should raise NoTiddlerError.
    """
    tiddler = TiddlerEntity("../nastyone", "bagone")
    with pytest.raises(NoTiddlerError):
        store.put(tiddler)


def test_put_and_get_dotted_file(store: StoreFacade, bagone: BagEntity):
    """
    Store and retrieve a tiddler beginning with '.' (e.g. .profile).
    The tiddler title should survive round-trip.
    """
    tiddlers0 = list(store.list_bag_tiddlers(bagone))
    tiddler1 = TiddlerEntity(".profile", "bagone")
    tiddler1.text = "alias ls ls -a"
    tiddler1.tags = ["foo"]
    store.put(tiddler1)
    tiddlers1 = list(store.list_bag_tiddlers(bagone))

    tiddler2 = TiddlerEntity(".profile", "bagone")
    tiddler2 = store.get(tiddler2)

    assert tiddler1.title == tiddler2.title
    assert tiddler1.text == tiddler2.text
    assert tiddler1.tags == tiddler2.tags
    assert tiddler2.text == "alias ls ls -a"
    assert tiddler2.tags == ["foo"]

    assert len(tiddlers1) == len(tiddlers0) + 1
