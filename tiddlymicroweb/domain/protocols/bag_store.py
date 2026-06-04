"""
Bag Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for bag storage implementations.
"""

from typing import Protocol, Any
from abc import abstractmethod

class BagStoreInterface(Protocol):
    """
    Interface for storing and retrieving bags.

    Bags are containers for tiddlers with their own policy.
    """

    @abstractmethod
    def list_bags(self) -> Any:
        """
        Retrieve a list of all bag objects in the system.
        """
        raise NotImplementedError

    @abstractmethod
    def list_bag_tiddlers(self, bag: Any) -> Any:
        """
        Retrieve a list of all tiddler objects in the named bag.
        """
        raise NotImplementedError
