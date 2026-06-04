"""
Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for storage implementations,
based on the TiddlyWeb StorageInterface.
"""

from typing import Protocol, Any, Optional


class StoreInterface(Protocol):
    """
    An implementation of the StoreInterface is a collection
    of methods that either store an object or retrieve an object.

    The interface is fairly simple: For the data entities that
    exist in the TiddlyMicroWeb system there (optionally) exists
    ``<entity>_put``, ``<entity>_get`` and ``<entity>_delete``
    methods.

    When ``<entity>_get`` is used, an empty object is provided.
    This object is filled by the store method.

    There are also five supporting methods: ``list_recipes``,
    ``list_bags``, ``list_users``, ``list_bag_tiddlers``, and
    ``list_tiddler_revisions`` that provide methods for getting
    a collection.

    If a method is not implemented by the StoreInterface,
    a StoreMethodNotImplemented exception is raised and the
    calling code is expected to handle that intelligently.
    """

    def __init__(
        self,
        store_config: Optional[dict] = None,
        environ: Optional[dict] = None
    ) -> None:
        """
        Initialize the store with configuration and environment.
        """
        ...

    def recipe_delete(self, recipe: Any) -> None:
        """
        Remove the recipe from the store.
        """
        ...

    def recipe_get(self, recipe: Any) -> None:
        """
        Get the indicated recipe from the store.
        """
        ...

    def recipe_put(self, recipe: Any) -> None:
        """
        Put recipe into the store.
        """
        ...

    def bag_delete(self, bag: Any) -> None:
        """
        Remove bag from the store, including the tiddlers
        contained by the bag.
        """
        ...

    def bag_get(self, bag: Any) -> None:
        """
        Get the indicated bag from the store.
        """
        ...

    def bag_put(self, bag: Any) -> None:
        """
        Put bag into the store.
        """
        ...

    def tiddler_delete(self, tiddler: Any) -> None:
        """
        Delete tiddler (and all its revisions) from the store.
        """
        ...

    def tiddler_get(self, tiddler: Any) -> None:
        """
        Get a tiddler from the store, returning a populated tiddler object.
        """
        ...

    def tiddler_put(self, tiddler: Any) -> None:
        """
        Put tiddler into the store.
        """
        ...

    def user_delete(self, user: Any) -> None:
        """
        Delete user from the store.
        """
        ...

    def user_get(self, user: Any) -> None:
        """
        Get user from the store.
        """
        ...

    def user_put(self, user: Any) -> None:
        """
        Put user into the store.
        """
        ...

    def list_recipes(self) -> Any:
        """
        Retrieve a list of all recipe objects in the system.
        """
        ...

    def list_bags(self) -> Any:
        """
        Retrieve a list of all bag objects in the system.
        """
        ...

    def list_bag_tiddlers(self, bag: Any) -> Any:
        """
        Retrieve a list of all tiddler objects in the named bag.
        """
        ...

    def list_users(self) -> Any:
        """
        Retrieve a list of all user objects in the system.
        """
        ...

    def list_tiddler_revisions(self, tiddler: Any) -> Any:
        """
        Retrieve a list of all the revision identifiers
        for the one tiddler.
        """
        ...

    def search(self, search_query: Any) -> Any:
        """
        Search the entire tiddler store for search_query.

        How search operates is entirely dependent on the StoreInterface
        implementation. The only requirement is that an iterator of
        tiddler objects is returned.
        """
        ...
