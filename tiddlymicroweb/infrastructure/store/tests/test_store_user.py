"""
Store and retrieve a user.

See about doing this lazily.
"""

from unittest.mock import MagicMock
import pytest

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface

from ...serialization.facade import SerializationFacade
from ...serialization.helpers.text import TextSerialization
from ...entities.user import UserEntity
from ..facade import StoreFacade
from ..helpers.mem_text import MemTextStoreHelper
from ..errors import NoUserError


@pytest.fixture(scope="module")
def store_helper():
    specialbag_mock = MagicMock(spec=SpecialBagInterface)
    helper = TextSerialization(specialbag_mock)
    serializer = SerializationFacade(helper)
    return MemTextStoreHelper(serializer)


@pytest.fixture(scope="module")
def store(store_helper):
    return StoreFacade(store_helper)


def test_simple_put(store: StoreFacade, store_helper: MemTextStoreHelper):
    user = UserEntity('cdent', note='foo')
    user.set_password('cowpig')
    user.add_role('ADMIN')
    user.add_role('BOSS')
    store.store.user_put(user)

    assert store_helper.mem_fs.exists("/store/users/cdent")


def test_simple_get(store: StoreFacade):
    user = UserEntity('cdent')
    user = store.store.user_get(user)

    assert user.note == 'foo'
    assert user.check_password('cowpig')
    assert sorted(user.list_roles()) == ['ADMIN', 'BOSS']
    assert not user.check_password('pigcow')


def test_failed_get(store: StoreFacade):
    with pytest.raises(NoUserError):
        store.store.user_get(UserEntity("nothere"))


def test_list_users(store: StoreFacade):
    user1 = UserEntity('test1')
    user2 = UserEntity('test2')
    store.store.user_put(user1)
    store.store.user_put(user2)

    users = list(store.list_users())
    assert len(users) == 3
    usernames = [user.usersign for user in users]
    assert 'test1' in usernames
    assert 'test2' in usernames
    assert 'cdent' in usernames
    assert 'laramie' not in usernames


def test_delete_users(store: StoreFacade):
    user = UserEntity('test1')
    store.store.user_delete(user)

    users = list(store.list_users())
    assert len(users) == 2
    usernames = [user.usersign for user in users]
    assert 'test1' not in usernames


def test_delete(store: StoreFacade, store_helper: MemTextStoreHelper):
    user = UserEntity('deleteme')
    user.note = 'delete me please'
    store.store.user_put(user)

    stored_user = UserEntity('deleteme')
    stored_user = store.store.user_get(stored_user)
    assert stored_user.note == 'delete me please'

    deleted_user = UserEntity('deleteme')
    store.store.user_delete(deleted_user)

    with pytest.raises(NoUserError):
        store.store.user_get(deleted_user)
    with pytest.raises(NoUserError):
        store.store.user_delete(deleted_user)


def test_complex_username(store: StoreFacade):
    username = 'test\u00BB\u00BBuser.com/foo'
    user = UserEntity(username)
    store.store.user_put(user)

    users = list(store.list_users())
    assert username in [user.usersign for user in users]

    user_out = UserEntity(username)
    user_out = store.store.user_get(user_out)
    assert user_out.usersign == username
