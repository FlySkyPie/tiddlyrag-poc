"""
Recipe Operations Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for operations on RecipeModel,
based on the legacy TiddlyWeb Recipe model methods.

The legacy Recipe model was anemic (data only), so this protocol defines
the operations that can be performed on RecipeModel instances.
"""

from typing import Protocol, Optional
from abc import abstractmethod

from tiddlymicroweb.domain.models.recipe import RecipeModel


class RecipeOperations(Protocol):
    """
    Interface for operations on RecipeModel.
    
    These operations correspond to methods from the legacy TiddlyWeb Recipe model.
    """
    @abstractmethod
    def set_recipe(self, recipe: RecipeModel, recipe_list: list) -> None:
        """
        Set the contents of the recipe list.
        
        Args:
            recipe: The recipe to set the list on
            recipe_list: A list of recipe entries
        """
        raise NotImplementedError

    @abstractmethod
    def get_recipe(self, recipe: RecipeModel, template: Optional[dict] = None) -> list:
        """
        Return the recipe list as a list of tuple pairs.
        
        If a template is provided, process template variables in the recipe.
        
        Args:
            recipe: The recipe to get the list from
            template: Optional template dict for variable substitution
            
        Returns:
            A list of recipe entries
        """
        raise NotImplementedError
