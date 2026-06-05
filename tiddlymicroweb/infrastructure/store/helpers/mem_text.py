import logging
import os
import simplejson
from urllib.parse import quote, unquote

from fs.memoryfs import MemoryFS
from fs.errors import FSError
from tiddlymicroweb.domain.store.protocol import StorageInterface

from ...bag.entity import BagEntity
from ...policy.entity import PolicyEntity
from ...recipe.entity import RecipeEntity
from ...tiddler.entity import TiddlerEntity
from ...entities.user import UserEntity
from ...serialization.facade import SerializationFacade
from ...store.errors import (
    NoBagError,
    NoRecipeError,
    NoTiddlerError,
    NoUserError,
    StoreEncodingError,
)

LOGGER = logging.getLogger(__name__)


class MemTextStoreHelper(StorageInterface):
    """
    An in-memory text-based StorageInterface using MemoryFS.
    """

    def __init__(
        self, serializer: SerializationFacade, store_config=None, environ=None
    ):
        if environ is None:
            environ = {}
        if store_config is None:
            store_config = {}
        self.environ = environ
        self.store_config = store_config

        self.serializer = serializer
        self.mem_fs = MemoryFS()
        
        # Use a fixed virtual root for the memory filesystem
        self._root = "/store"
        self._init_store()

    def _init_store(self):
        """
        Initialize base directory structure inside MemoryFS.
        """
        if not self.mem_fs.exists(self._store_root()):
            self.mem_fs.makedirs(self._store_root())
            for name in ["bags", "recipes", "users"]:
                path = os.path.join(self._store_root(), name)
                if not self.mem_fs.exists(path):
                    self.mem_fs.makedirs(path)

    def recipe_delete(self, recipe):
        """
        Remove a recipe irrevocably from the memory store.
        """
        try:
            recipe_path = self._recipe_path(recipe)
            if not self.mem_fs.exists(recipe_path):
                raise NoRecipeError(f"{recipe_path} not present")
            self.mem_fs.remove(recipe_path)
        except (NoRecipeError, StoreEncodingError) as exc:
            raise NoRecipeError(exc)
        except Exception as exc:
            raise IOError(f"unable to delete recipe {recipe.name}: {exc}")

    def recipe_get(self, recipe):
        """
        Fill recipe with data from the memory store.
        """
        try:
            recipe_path = self._recipe_path(recipe)
            if not self.mem_fs.exists(recipe_path):
                raise NoRecipeError(f"{recipe_path} not present")
            self.serializer.object = recipe
            recipe_string = self.mem_fs.readtext(recipe_path)
        except StoreEncodingError as exc:
            raise NoRecipeError(exc)
        except (IOError, FSError) as exc:
            raise NoRecipeError(f"unable to get recipe {recipe.name}: {exc}")

        return self.serializer.from_string(recipe_string)

    def recipe_put(self, recipe):
        """
        Put recipe into the memory store.
        """
        try:
            recipe_path = self._recipe_path(recipe)
            self.serializer.object = recipe
            self.mem_fs.writetext(recipe_path, self.serializer.to_string())
        except StoreEncodingError as exc:
            raise NoRecipeError(exc)

    def bag_delete(self, bag):
        """
        Delete bag and all its contained tiddlers from the memory store.
        """
        bag_path = self._bag_path(bag.name)
        try:
            if not self.mem_fs.exists(bag_path):
                raise NoBagError(f"{bag_path} not present")
            self.mem_fs.removetree(bag_path)
        except NoBagError:
            raise
        except Exception as exc:
            raise IOError(f"unable to delete bag {bag.name}: {exc}")

    def bag_get(self, bag):
        """
        Fill bag with metadata from the memory store.
        """
        bag_path = self._bag_path(bag.name)
        try:
            bag.desc = self._read_bag_description(bag_path)
            bag.policy = self._read_policy(bag_path)
        except (IOError, FSError) as exc:
            raise NoBagError(
                f"unable to read policy or description at {bag_path}: {exc}"
            )
        return bag

    def bag_put(self, bag):
        """
        Put bag metadata structure into the memory store.
        """
        bag_path = self._bag_path(bag.name)
        tiddlers_dir = self._tiddlers_dir(bag.name)

        if not self.mem_fs.exists(bag_path):
            self.mem_fs.makedirs(bag_path)

        if not self.mem_fs.exists(tiddlers_dir):
            self.mem_fs.makedirs(tiddlers_dir)

        self._write_bag_description(bag.desc, bag_path)
        self._write_policy(bag.policy, bag_path)

    def tiddler_delete(self, tiddler):
        """
        Irrevocably remove tiddler container directory from MemoryFS.
        """
        try:
            tiddler_base_filename = self._tiddler_base_filename(tiddler)
            if not self.mem_fs.exists(tiddler_base_filename):
                raise NoTiddlerError(f"{tiddler_base_filename} not present")
            self.mem_fs.removetree(tiddler_base_filename)
        except NoTiddlerError:
            raise
        except Exception as exc:
            raise IOError(f"unable to delete {tiddler.title}: {exc}")

    def tiddler_get(self, tiddler):
        """
        Fill tiddler with revision data from the memory store.
        """
        try:
            tiddler = self._read_tiddler_revision(tiddler)
            first_rev = TiddlerEntity(tiddler.title)
            first_rev.bag = tiddler.bag
            first_rev = self._read_tiddler_revision(first_rev, index=-1)
            tiddler.created = first_rev.modified
            tiddler.creator = first_rev.modifier
            return tiddler
        except (IOError, FSError) as exc:
            raise NoTiddlerError(f"no tiddler for {tiddler.title}: {exc}")

    def tiddler_put(self, tiddler):
        """
        Write a tiddler revision into MemoryFS.
        """
        tiddler_base_filename = self._tiddler_base_filename(tiddler)
        if not self.mem_fs.exists(tiddler_base_filename):
            try:
                self.mem_fs.makedirs(tiddler_base_filename)
            except Exception as exc:
                raise NoTiddlerError(f"unable to put tiddler: {exc}")

        # MemoryFS operations are natively thread-safe/isolated in memory;
        # file-based locking logic from FileUtilities is bypassed.
        tiddler.revision = None
        revision = self._tiddler_revision_filename(tiddler) + 1
        tiddler_filename = self._tiddler_full_filename(tiddler, revision)

        representation = self.serializer.serialization.tiddler_as(
            tiddler, omit_empty=True, omit_members=["creator"]
        )
        self.mem_fs.writetext(tiddler_filename, representation)
        tiddler.revision = revision

    def user_delete(self, user):
        """
        Delete user from the memory store.
        """
        try:
            user_path = self._user_path(user)
            if not self.mem_fs.exists(user_path):
                raise NoUserError(f"{user_path} not present")
            self.mem_fs.remove(user_path)
        except NoUserError:
            raise
        except Exception as exc:
            raise IOError(f"unable to delete {user.usersign}: {exc}")

    def user_get(self, user):
        """
        Fill user with data serialized in MemoryFS.
        """
        try:
            user_path = self._user_path(user)
            if not self.mem_fs.exists(user_path):
                raise NoUserError(f"{user_path} not present")
            user_info = self.mem_fs.readtext(user_path)
            user_data = simplejson.loads(user_info)
            for key, value in user_data.items():
                if key == "roles":
                    user.roles = set(value)
                    continue
                if key == "password":
                    key = "_password"
                user.__setattr__(key, value)
            return user
        except (IOError, FSError) as exc:
            raise NoUserError(f"unable to get user {user.usersign}: {exc}")

    def user_put(self, user):
        """
        Put serialized user data into MemoryFS.
        """
        user_path = self._user_path(user)
        user_dict = {}
        for key in ["usersign", "note", "_password", "roles"]:
            value = user.__getattribute__(key)
            if key == "roles":
                user_dict[key] = list(value)
                continue
            if key == "_password":
                key = "password"
            user_dict[key] = value
        user_info = simplejson.dumps(user_dict, indent=0)
        self.mem_fs.writetext(user_path, user_info)

    def list_recipes(self):
        """
        List all recipes in the memory store.
        """
        path = os.path.join(self._store_root(), "recipes")
        recipes = self._files_in_dir(path)
        return (RecipeEntity(unquote(recipe)) for recipe in recipes)

    def list_bags(self):
        """
        List all bags in the memory store.
        """
        bags = self._bag_filenames()
        return (BagEntity(unquote(bag)) for bag in bags)

    def list_bag_tiddlers(self, bag):
        """
        List all tiddlers matching the bag container directory within MemoryFS.
        """
        tiddlers_dir = self._tiddlers_dir(bag.name)
        try:
            tiddlers = (
                filename
                for filename in self._files_in_dir(tiddlers_dir)
                if self.mem_fs.isdir(os.path.join(tiddlers_dir, filename))
            )
        except Exception as exc:
            raise NoBagError(f"unable to list tiddlers in bag: {exc}")
        for title in tiddlers:
            title = unquote(title)
            tiddler = TiddlerEntity(title, bag.name)
            yield tiddler

    def list_users(self):
        """
        List all users in the memory store.
        """
        path = os.path.join(self._store_root(), "users")
        users = self._files_in_dir(path)
        return (UserEntity(unquote(user)) for user in users)

    def list_tiddler_revisions(self, tiddler):
        """
        List sorted numeric revision numbers for a given tiddler.
        """
        tiddler_base_filename = self._tiddler_base_filename(tiddler)
        try:
            revisions = sorted(
                int(x) for x in self._numeric_files_in_dir(tiddler_base_filename)
            )
        except Exception as exc:
            raise NoTiddlerError(f"unable to list revisions in tiddler: {exc}")
        revisions.reverse()
        return revisions

    def search(self, search_query):
        """
        Perform a grep-like string search inside MemoryFS contents.
        """
        bag_filenames = self._bag_filenames()
        query = search_query.lower()

        for bagname in bag_filenames:
            bagname = unquote(bagname)
            tiddler_dir = self._tiddlers_dir(bagname)
            tiddler_files = self._files_in_dir(tiddler_dir)
            for tiddler_name in tiddler_files:
                tiddler = TiddlerEntity(title=unquote(tiddler_name), bag=bagname)
                try:
                    revision_id = self.list_tiddler_revisions(tiddler)[0]
                    if query in tiddler.title.lower():
                        yield tiddler
                        continue
                    
                    full_filename = self._tiddler_full_filename(tiddler, revision_id)
                    tiddler_content = self.mem_fs.readtext(full_filename)
                    for line in tiddler_content.splitlines():
                        if query in line.lower():
                            yield tiddler
                            break
                except (Exception, NoTiddlerError) as exc:
                    LOGGER.warning(
                        "malformed tiddler during search: %s:%s, %s",
                        bagname,
                        tiddler_name,
                        exc,
                    )
        return

    # --- Internal Utilities Mapping to MemoryFS ---

    def _bag_filenames(self):
        path = os.path.join(self._store_root(), "bags")
        return self._files_in_dir(path)

    def _bag_path(self, bag_name):
        try:
            return os.path.join(self._store_root(), "bags", _encode_filename(bag_name))
        except (AttributeError, StoreEncodingError) as exc:
            raise NoBagError(f"No bag name: {exc}")

    def _files_in_dir(self, path):
        if not self.mem_fs.exists(path):
            return []
        return self.mem_fs.listdir(path)

    def _numeric_files_in_dir(self, path):
        return (x for x in self._files_in_dir(path) if x.isdigit())

    def _read_tiddler_file(self, tiddler, tiddler_filename):
        tiddler_string = self.mem_fs.readtext(tiddler_filename)
        self.serializer.object = tiddler
        self.serializer.from_string(tiddler_string)
        return tiddler

    def _read_tiddler_revision(self, tiddler, index=0):
        tiddler_revision = self._tiddler_revision_filename(tiddler, index=index)
        tiddler_filename = self._tiddler_full_filename(tiddler, tiddler_revision)
        tiddler = self._read_tiddler_file(tiddler, tiddler_filename)
        tiddler.revision = tiddler_revision
        return tiddler

    def _read_bag_description(self, bag_path):
        desc_filename = os.path.join(bag_path, "description")
        if not self.mem_fs.exists(desc_filename):
            return ""
        return self.mem_fs.readtext(desc_filename)

    def _read_policy(self, bag_path):
        policy_filename = os.path.join(bag_path, "policy")
        policy = self.mem_fs.readtext(policy_filename)
        policy_data = simplejson.loads(policy)
        policy = PolicyEntity()
        for key, value in policy_data.items():
            policy.__setattr__(key, value)
        return policy

    def _recipe_path(self, recipe):
        return os.path.join(
            self._store_root(), "recipes", _encode_filename(recipe.name)
        )

    def _store_root(self):
        return self._root

    def _tiddler_base_filename(self, tiddler):
        bag_name = tiddler.bag
        store_dir = self._tiddlers_dir(bag_name)

        if not self.mem_fs.exists(store_dir):
            raise NoBagError(f"{store_dir} does not exist")

        try:
            return os.path.join(store_dir, _encode_filename(tiddler.title))
        except StoreEncodingError as exc:
            raise NoTiddlerError(exc)

    def _tiddler_full_filename(self, tiddler, revision):
        return os.path.join(
            self._tiddlers_dir(tiddler.bag),
            _encode_filename(tiddler.title),
            str(revision),
        )

    def _tiddlers_dir(self, bag_name):
        return os.path.join(self._bag_path(bag_name), "tiddlers")

    def _tiddler_revision_filename(self, tiddler, index=0):
        revision = 0
        if tiddler.revision:
            revision = tiddler.revision
        else:
            revisions = self.list_tiddler_revisions(tiddler)
            if revisions:
                revision = revisions[index]

        try:
            revision = int(revision)
        except ValueError:
            raise NoTiddlerError(f"{revision} is not a valid revision id")

        return revision

    def _user_path(self, user):
        return os.path.join(
            self._store_root(), "users", _encode_filename(user.usersign)
        )

    def _write_bag_description(self, desc, bag_path):
        desc_filename = os.path.join(bag_path, "description")
        self.mem_fs.writetext(desc_filename, desc)

    def _write_policy(self, policy, bag_path):
        policy_dict = {}
        for key in PolicyEntity.attributes:
            policy_dict[key] = policy.__getattribute__(key)
        policy_string = simplejson.dumps(policy_dict)
        policy_filename = os.path.join(bag_path, "policy")
        self.mem_fs.writetext(policy_filename, policy_string)


def _encode_filename(filename):
    """
    utf-8 encode, then url escape, some filename.
    """
    if not filename or "../" in filename:
        raise StoreEncodingError("invalid name for entity")
    return quote(filename.encode("utf-8"), safe=".!~*'()")