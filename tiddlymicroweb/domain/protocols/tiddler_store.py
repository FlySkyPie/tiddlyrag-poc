"""
Tiddler Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for tiddler storage implementations.
"""

from typing import Protocol, Any, Optional


class TiddlerStoreInterface(Protocol):
    """
    Interface for storing and retrieving tiddlers.
    
    Tiddlers are the basic unit of content in TiddlyWeb.
    """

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

    def list_bag_tiddlers(self, bag: Any) -> Any:
        """
        Retrieve a list of all tiddler objects in the named bag.
        """
        ...

    def list_tiddler_revisions(self, tiddler: Any) -> Any:
        """
        Retrieve a list of all the revision identifiers
        for the one tiddler.
        """
        ...
