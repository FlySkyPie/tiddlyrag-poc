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


expected_stored_text = """modifier: AuthorOne
modified: 200803030303
tags: tagone tagtwo [[tag five]]

c tiddler one content
"""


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
def tiddlers():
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

    return [TiddlerOne, TiddlerTwo, TiddlerThree]


def test_simple_put(
    store: StoreFacade,
    store_helper: MemTextStoreHelper,
    tiddlers: list[TiddlerEntity],
):
    """
    put a tiddler to disk and make sure it is there.
    """
    # Ensure the bag exists in the store
    bagone = BagEntity("bagone")
    store.put(bagone)

    tiddler = tiddlers[0]
    tiddler.bag = bagone.name
    tiddler.text = "c tiddler one content"
    tiddler.tags = ["tagone", "tagtwo", "tag five"]
    tiddler.modified = "200803030303"
    store.put(tiddler)

    # Verify the revision directory exists in the in-memory store
    expected_dir = "/store/bags/bagone/tiddlers/TiddlerOne/1"
    assert store_helper.mem_fs.exists(expected_dir)

    with store_helper.mem_fs.open(expected_dir) as fh:
        text = fh.read()

    assert text == expected_stored_text


def test_simple_get(store: StoreFacade):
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


def test_get_revision(store: StoreFacade):
    """
    Test we are able to retrieve a particular revision.
    """
    bagone = BagEntity("bagone")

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
    tiddler = TiddlerEntity("RevisionTiddler", "bagone")

    assert store_helper.mem_fs.exists("/store/bags/bagone/tiddlers/RevisionTiddler")
    store.delete(tiddler)
    assert not store_helper.mem_fs.exists("/store/bags/bagone/tiddlers/RevisionTiddler")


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


def test_failed_delete_perms(store_helper: MemTextStoreHelper):
    tiddler = TiddlerEntity('TiddlerOne', 'bagone')

    assert store_helper.mem_fs.exists("store/bags/bagone/tiddlers/TiddlerOne")

    # Can't test in MemoryFS
    # os.chmod(path, 0o555)
    # with py.test.raises(IOError):
    #     store.delete(tiddler)
    # os.chmod(path, 0o755)

def test_store_lock():
    """
    Make the sure the locking system throws the proper lock.
    """

    # Skip for now
    # write_lock('store/bags')
    # with py.test.raises(LockError):
    #     write_lock("store/bags")

    # write_lock('store/bags' + '/bagone/tiddlers/foobar')
    # tiddler = Tiddler('foobar')
    # tiddler.text = 'hello'
    # tiddler.bag = u'bagone'
    # with py.test.raises(StoreLockError):
    #     store.put(tiddler)

def test_put_with_slash(store: StoreFacade):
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


def test_bad_filename(store: StoreFacade):
    """
    If there is ../ in the tiddler name, the store should raise NoTiddlerError.
    """
    tiddler = TiddlerEntity("../nastyone", "bagone")
    with pytest.raises(NoTiddlerError):
        store.put(tiddler)


def test_put_and_get_dotted_file(store: StoreFacade):
    """
    Store and retrieve a tiddler beginning with '.' (e.g. .profile).
    The tiddler title should survive round-trip.
    """
    tiddlers0 = list(store.list_bag_tiddlers(BagEntity('bagone')))
    tiddler1 = TiddlerEntity(".profile", "bagone")
    tiddler1.text = "alias ls ls -a"
    tiddler1.tags = ["foo"]
    store.put(tiddler1)
    tiddlers1 = list(store.list_bag_tiddlers(BagEntity('bagone')))

    tiddler2 = TiddlerEntity(".profile", "bagone")
    tiddler2 = store.get(tiddler2)

    assert tiddler1.title == tiddler2.title
    assert tiddler1.text == tiddler2.text
    assert tiddler1.tags == tiddler2.tags
    assert tiddler2.text == "alias ls ls -a"
    assert tiddler2.tags == ["foo"]

    assert len(tiddlers1) == len(tiddlers0) + 1
