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

from tiddlymicroweb.domain.protocols.store import StoreInterface
from tiddlymicroweb.domain.protocols.store_facade import StoreFacadeInterface
from tiddlymicroweb.domain.store.protocol import StorageInterface

from .errors import (
    NoBagError,
    NoRecipeError,
    NoTiddlerError,
    NoUserError,
    StoreEncodingError,
    StoreError,
    StoreMethodNotImplemented,
)


class StoreFacade(StoreInterface, StoreFacadeInterface):
    """
    A facade that wraps a :py:class:`StorageInterface` and provides
    polymorphic ``get``, ``put``, ``delete`` dispatch along with
    collection listing methods.

    Entity classes in the new domain model carry a ``Model`` suffix
    (e.g. ``BagModel``, ``TiddlerModel``).  The facade strips the
    ``Model`` suffix and converts the name to lower case to build the
    target storage method name (e.g. ``bag_get``, ``tiddler_put``).
    """

    def __init__(self, store: StorageInterface):
        """
        Initialise the facade with the underlying storage.

        :param store: An instance implementing :py:class:`StorageInterface`.
        """
        self.store = store

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _resolve_entity_name(storable: object) -> str:
        """
        Return the lower-cased entity name for *storable*.

        Domain model classes use a ``Model`` suffix (e.g. ``BagModel``,
        ``TiddlerModel``).  This method strips that suffix so that the
        resulting name can be used to build storage method names like
        ``bag_get``, ``tiddler_put``, etc.

        For legacy or non-``Model`` classes the raw class name is used.
        """
        class_name = storable.__class__.__name__
        if class_name.endswith("Model"):
            return class_name[: -len("Model")].lower()
        return class_name.lower()

    def _figure_function(self, activity: str, storable: object):
        """
        Resolve the callable on *self.store* that handles the requested
        *activity* (``get``, ``put``, ``delete``) for *storable*.

        The lookup builds a method name of the form ``{entity}_{activity}``
        (e.g. ``bag_get``, ``tiddler_put``, ``recipe_delete``) and returns
        the corresponding attribute from the underlying storage.

        :raises StoreMethodNotImplemented: when the storage does not provide
            the required method.
        """
        entity_name = self._resolve_entity_name(storable)
        try:
            return getattr(self.store, f"{entity_name}_{activity}")
        except AttributeError as exc:
            raise StoreMethodNotImplemented(
                f"storage does not implement {entity_name}_{activity}: {exc}"
            )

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
        func = self._figure_function("get", thing)
        thing = func(thing)
        thing.store = self
        return thing

    def put(self, thing):
        """
        Persist *thing* to the store.
        """
        func = self._figure_function("put", thing)
        return func(thing)

    def delete(self, thing):
        """
        Remove *thing* from the store.
        """
        func = self._figure_function("delete", thing)
        return func(thing)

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
