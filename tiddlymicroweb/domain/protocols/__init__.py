"""
Protocol interfaces for TiddlyMicroWeb domain layer.

This package contains Protocol definitions for various storage interfaces:
- StoreInterface: Main store interface combining all others
- TiddlerStoreInterface: Tiddler CRUD operations
- UserStoreInterface: User CRUD operations
- BagStoreInterface: Bag CRUD operations
- RecipeStoreInterface: Recipe CRUD operations
- SearchableInterface: Search functionality
"""

from tiddlymicroweb.domain.protocols.store import StoreInterface
from tiddlymicroweb.domain.protocols.tiddler_store import TiddlerStoreInterface
from tiddlymicroweb.domain.protocols.user_store import UserStoreInterface
from tiddlymicroweb.domain.protocols.bag_store import BagStoreInterface
from tiddlymicroweb.domain.protocols.recipe_store import RecipeStoreInterface
from tiddlymicroweb.domain.protocols.searchable import SearchableInterface

__all__ = [
    "StoreInterface",
    "TiddlerStoreInterface",
    "UserStoreInterface",
    "BagStoreInterface",
    "RecipeStoreInterface",
    "SearchableInterface",
]
