"""
Searchable Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for searchable storage implementations.
"""

from typing import Protocol, Any, Optional


class SearchableInterface(Protocol):
    """
    Interface for searching tiddlers in the store.
    
    Search implementations can vary widely - full-text search,
    metadata search, tag-based search, etc.
    """

    def search(self, search_query: Any) -> Any:
        """
        Search the entire tiddler store for search_query.

        How search operates is entirely dependent on the implementation.
        The only requirement is that an iterator of tiddler objects is returned.
        """
        ...
