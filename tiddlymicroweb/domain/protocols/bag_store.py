"""
Bag Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for bag storage implementations.
"""

from typing import Protocol, Any, Optional


class BagStoreInterface(Protocol):
    """
    Interface for storing and retrieving bags.
    
    Bags are containers for tiddlers with their own policy.
    """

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

    def list_bags(self) -> Any:
        """
        Retrieve a list of all bag objects in the system.
        """
        ...
