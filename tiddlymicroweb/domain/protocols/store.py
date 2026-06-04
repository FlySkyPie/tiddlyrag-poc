"""
Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for storage implementations,
based on the TiddlyWeb StorageInterface.

The StoreInterface combines all the specialized store protocols:
- TiddlerStoreInterface: for tiddler operations
- UserStoreInterface: for user operations
- BagStoreInterface: for bag operations
- RecipeStoreInterface: for recipe operations
- SearchableInterface: for search operations
"""

from typing import Protocol, Optional
from abc import abstractmethod

from tiddlymicroweb.domain.protocols.tiddler_store import TiddlerStoreInterface
from tiddlymicroweb.domain.protocols.user_store import UserStoreInterface
from tiddlymicroweb.domain.protocols.bag_store import BagStoreInterface
from tiddlymicroweb.domain.protocols.recipe_store import RecipeStoreInterface
from tiddlymicroweb.domain.protocols.searchable import SearchableInterface
from tiddlymicroweb.domain.protocols.store_facade import StoreFacadeInterface


class StoreInterface(
    StoreFacadeInterface,
    TiddlerStoreInterface,
    UserStoreInterface,
    BagStoreInterface,
    RecipeStoreInterface,
    SearchableInterface,
    Protocol,
):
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

    This interface inherits from:
    - TiddlerStoreInterface: tiddler_delete, tiddler_get, tiddler_put,
                           list_bag_tiddlers, list_tiddler_revisions
    - UserStoreInterface: user_delete, user_get, user_put, list_users
    - BagStoreInterface: bag_delete, bag_get, bag_put, list_bags
    - RecipeStoreInterface: recipe_delete, recipe_get, recipe_put, list_recipes
    - SearchableInterface: search
    """

    @abstractmethod
    def __init__(
        self, store_config: Optional[dict] = None, environ: Optional[dict] = None
    ) -> None:
        """
        Initialize the store with configuration and environment.
        """
        raise NotImplementedError
