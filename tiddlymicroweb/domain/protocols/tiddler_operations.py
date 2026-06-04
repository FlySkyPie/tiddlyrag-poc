"""
Tiddler Operations Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for operations on TiddlerModel,
based on the legacy TiddlyWeb Tiddler model methods.

The legacy Tiddler model was anemic (data only), so this protocol defines
the operations that can be performed on TiddlerModel instances.
"""

from typing import Protocol
from abc import abstractmethod

from tiddlymicroweb.domain.models.tiddler import TiddlerModel


class TiddlerOperations(Protocol):
    """
    Interface for operations on TiddlerModel.
    
    These operations correspond to methods from the legacy TiddlyWeb Tiddler model.
    """

    @abstractmethod
    def get_creator(self, tiddler: TiddlerModel) -> str:
        """
        Get the creator of a tiddler.
        
        If creator is not set, returns the modifier.
        
        Args:
            tiddler: The tiddler to get the creator from
            
        Returns:
            The creator string
        """
        raise NotImplementedError

    @abstractmethod
    def set_creator(self, tiddler: TiddlerModel, creator: str) -> None:
        """
        Set the creator of a tiddler.
        
        Args:
            tiddler: The tiddler to set the creator on
            creator: The creator string to set
        """
        raise NotImplementedError
