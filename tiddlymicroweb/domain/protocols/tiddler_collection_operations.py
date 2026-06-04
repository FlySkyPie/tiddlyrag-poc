"""
Tiddler Collection Operations Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for operations on CollectionModel
and TiddlersModel, based on the legacy TiddlyWeb Collections model methods.

The legacy Collection model was anemic (data only), so this protocol defines
the operations that can be performed on collection model instances.
"""

from typing import Protocol, Any
from abc import abstractmethod

from tiddlymicroweb.domain.models.collection import CollectionModel, TiddlersModel
from tiddlymicroweb.domain.models.tiddler import TiddlerModel


class TiddlerCollectionOperations(Protocol):
    """
    Interface for operations on CollectionModel and TiddlersModel.
    
    These operations correspond to methods from the legacy TiddlyWeb
    Collections model (Collection, Container, Tiddlers classes).
    """

    @abstractmethod
    def collection_contains(self, collection: CollectionModel, item: Any) -> bool:
        """
        Check if an item is in the collection.
        
        Args:
            collection: The collection to check
            item: The item to look for
            
        Returns:
            True if the item is in the collection
        """
        raise NotImplementedError

    @abstractmethod
    def add_to_collection(self, collection: CollectionModel, thing: Any) -> None:
        """
        Add an item to the collection, updating the digest and modified info.
        
        Args:
            collection: The collection to add to
            thing: The item to add
        """
        raise NotImplementedError

    @abstractmethod
    def get_collection_hexdigest(self, collection: CollectionModel) -> str:
        """
        Get the hex representation of the hash digest of the collection.
        
        Args:
            collection: The collection to get the digest from
            
        Returns:
            A hex string representing the collection's digest
        """
        raise NotImplementedError

    @abstractmethod
    def add_to_tiddlers(self, tiddlers: TiddlersModel, tiddler: TiddlerModel) -> None:
        """
        Add a tiddler reference to the tiddlers collection.
        
        If the store is set and the tiddler is not loaded, it will be loaded.
        If collections.use_memory is False, a reference is added instead of
        the full tiddler.
        
        Args:
            tiddlers: The TiddlersModel to add to
            tiddler: The TiddlerModel to add
        """
        raise NotImplementedError
