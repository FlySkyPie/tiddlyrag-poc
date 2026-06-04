"""
Recipe Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for recipe storage implementations.
"""

from typing import Protocol, Any


class RecipeStoreInterface(Protocol):
    """
    Interface for storing and retrieving recipes.

    Recipes are collections of bags with filtering rules.
    """

    def list_recipes(self) -> Any:
        """
        Retrieve a list of all recipe objects in the system.
        """
        ...
