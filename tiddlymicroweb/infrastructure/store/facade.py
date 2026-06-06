"""
StoreFacade — polymorphic facade over a StorageInterface.

This module provides the facade for accessing one of many possible
storage modules which provide persistence for entities. It mirrors the
pattern established in the legacy ``tiddlyweb.store.Store``:

- ``get(thing)``, ``put(thing)``, ``delete(thing)`` dispatch based on
  the runtime class of ``thing``, calling the appropriate
  ``<entity>_get`` / ``<entity>_put`` / ``<entity>_delete`` method on
  the underlying :py:class:`StorageInterface`.
- ``list_bags``, ``list_recipes``, ``list_bag_tiddlers``,
  ``list_tiddler_revisions``, ``list_users`` and ``search`` are
  delegated directly to the storage.
"""

from tiddlymicroweb.domain.protocols.specialbag import SpecialBagInterface
from tiddlymicroweb.domain.protocols.store import StoreInterface
from tiddlymicroweb.domain.protocols.store_facade import StoreFacadeInterface
from tiddlymicroweb.domain.protocols.entity_retrievor import EntityRetrievorInterface
from tiddlymicroweb.domain.store.protocol import StorageInterface
from tiddlymicroweb.domain.models.bag import BagModel
from tiddlymicroweb.domain.models.tiddler import TiddlerModel
from tiddlymicroweb.domain.models.recipe import RecipeModel
from tiddlymicroweb.domain.models.user import UserModel

from ..specialbag.errors import SpecialBagError

from .errors import StoreError, NoBagError, NoTiddlerError


class StoreFacade(StoreInterface, StoreFacadeInterface, EntityRetrievorInterface):
    """
    A facade that wraps a :py:class:`StorageInterface` and provides
    polymorphic ``get``, ``put``, ``delete`` dispatch along with
    collection listing methods.

    Entity classes in the new domain model carry a ``Model`` suffix
    (e.g. ``BagModel``, ``TiddlerModel``).  The facade strips the
    ``Model`` suffix and converts the name to lower case to build the
    target storage method name (e.g. ``bag_get``, ``tiddler_put``).
    """

    def __init__(
        self,
        store: StorageInterface,
        specialbag: SpecialBagInterface | None = None,
    ):
        """
        Initialise the facade with the underlying storage.

        :param store: An instance implementing :py:class:`StorageInterface`.
        """
        self.store = store
        self.specialbag = specialbag

    # ------------------------------------------------------------------
    # Polymorphic CRUD  (StoreFacadeInterface)
    # ------------------------------------------------------------------

    def get(self, thing):
        """
        Retrieve *thing* from the store.

        The provided object is updated in place and its ``store``
        attribute is set to *self* so that the entity can later be
        re-stored or used for further operations.
        """
        if isinstance(thing, BagModel):
            thing = self.store.bag_get(thing)
            thing.store = self
            return thing
        if isinstance(thing, TiddlerModel):
            retriever = None

            if self.specialbag is not None:
                retriever = self.specialbag.get_bag_retriever({}, thing.bag)
            if retriever:
                try:
                    thing = retriever[1](thing)
                except SpecialBagError as exc:
                    raise NoTiddlerError(
                        "unable to get special tiddler: %s:%s:%s"
                        % (thing.bag, thing.title, exc)
                    )
                thing.store = self
                # self._do_hook('get', thing)
                return thing

            thing = self.store.tiddler_get(thing)
            thing.store = self
            return thing
        if isinstance(thing, RecipeModel):
            thing = self.store.recipe_get(thing)
            thing.store = self
            return thing
        if isinstance(thing, UserModel):
            thing = self.store.user_get(thing)
            thing.store = self
            return thing

        raise AttributeError(
            f"storage does not implement for unexpected type: {type(thing).__name__}"
        )

    def put(self, thing):
        """
        Persist *thing* to the store.
        """
        if isinstance(thing, BagModel):
            return self.store.bag_put(thing)
        if isinstance(thing, TiddlerModel):
            return self.store.tiddler_put(thing)
        if isinstance(thing, RecipeModel):
            return self.store.recipe_put(thing)
        if isinstance(thing, UserModel):
            return self.store.user_put(thing)

        raise AttributeError(
            f"storage does not implement for unexpected type: {type(thing).__name__}"
        )

    def delete(self, thing):
        """
        Remove *thing* from the store.
        """
        if isinstance(thing, BagModel):
            return self.store.bag_delete(thing)
        if isinstance(thing, TiddlerModel):
            return self.store.tiddler_delete(thing)
        if isinstance(thing, RecipeModel):
            return self.store.recipe_delete(thing)
        if isinstance(thing, UserModel):
            return self.store.user_delete(thing)

        raise AttributeError(
            f"storage does not implement for unexpected type: {type(thing).__name__}"
        )

    # ------------------------------------------------------------------
    # Collection listings  (BagStoreInterface / RecipeStoreInterface / …)
    # ------------------------------------------------------------------

    def list_bags(self):
        """
        List all available bags in the system.
        """
        return self.store.list_bags()

    def list_bag_tiddlers(self, bag):
        """
        List all tiddler references in *bag*.
        """
        retriever = None

        if self.specialbag is not None:
            retriever = self.specialbag.get_bag_retriever({}, bag.name)
        if retriever:
            try:
                return retriever[0](bag.name)
            except SpecialBagError as exc:
                raise NoBagError("unable to get special bag: %s: %s" % (bag.name, exc))

        return self.store.list_bag_tiddlers(bag)

    def list_recipes(self):
        """
        List all available recipes in the system.
        """
        return self.store.list_recipes()

    def list_tiddler_revisions(self, tiddler):
        """
        List revision identifiers for *tiddler* (newest first).
        """
        return self.store.list_tiddler_revisions(tiddler)

    def list_users(self):
        """
        List all available users in the system.
        """
        return self.store.list_users()

    # ------------------------------------------------------------------
    # Search  (SearchableInterface)
    # ------------------------------------------------------------------

    def search(self, search_query):
        """
        Search the entire tiddler store for *search_query*.

        How search operates is entirely dependent on the underlying
        :py:class:`StorageInterface` implementation.  The only
        requirement is that an iterator of tiddler objects is returned.
        """
        return self.store.search(search_query)

    def get_entity(self, entity):
        """
        Load the provided entity from the store if it has not already
        been loaded. If it can't be found, still return the same entity,
        just keep it empty.

        This works for tiddlers, bags and recipes. Not users!
        """
        if self and not entity.store:
            try:
                try:
                    stored_entity = entity.__class__(entity.title, entity.bag)
                    if entity.revision:
                        stored_entity.revision = entity.revision
                except AttributeError:
                    stored_entity = entity.__class__(entity.name)
                stored_entity = self.get(stored_entity)
            except (AttributeError, StoreError):
                stored_entity = entity
        else:
            stored_entity = entity
        return stored_entity
