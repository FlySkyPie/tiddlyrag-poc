"""
Recipe Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for recipe storage implementations.
"""

from typing import Protocol, Any, Optional


class RecipeStoreInterface(Protocol):
    """
    Interface for storing and retrieving recipes.
    
    Recipes are collections of bags with filtering rules.
    """

    def recipe_delete(self, recipe: Any) -> None:
        """
        Remove the recipe from the store.
        """
        ...

    def recipe_get(self, recipe: Any) -> None:
        """
        Get the indicated recipe from the store.
        """
        ...

    def recipe_put(self, recipe: Any) -> None:
        """
        Put recipe into the store.
        """
        ...

    def list_recipes(self) -> Any:
        """
        Retrieve a list of all recipe objects in the system.
        """
        ...
