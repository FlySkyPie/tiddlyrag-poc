"""
Tiddler Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for tiddler storage implementations.
"""

from typing import Protocol, Any
from abc import abstractmethod


class TiddlerStoreInterface(Protocol):
    """
    Interface for storing and retrieving tiddlers.

    Tiddlers are the basic unit of content in TiddlyWeb.
    """

    @abstractmethod
    def list_tiddler_revisions(self, tiddler: Any) -> Any:
        """
        Retrieve a list of all the revision identifiers
        for the one tiddler.
        """
        raise NotImplementedError
