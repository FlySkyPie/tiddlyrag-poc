"""
Recipe Entity - Infrastructure implementation of Recipe operations.

This module provides the RecipeEntity class that combines the RecipeModel
(data) with RecipeOperations (behavior) based on the legacy TiddlyWeb Recipe model.
"""

import re

from tiddlymicroweb.domain.models.recipe import RecipeModel
from tiddlymicroweb.domain.protocols.recipe_operations import RecipeOperations


# Regex patterns for template variable processing
RECIPE_TEMPLATE_RE = re.compile(r'{{ (\w+) }}')
RECIPE_TEMPLATE_DEFAULT_RE = re.compile(r'{{ (\w+):(\w+) }}')


class RecipeEntity(RecipeModel, RecipeOperations):
    """
    A Recipe is an ordered list that represents a program for creating a
    collection of Tiddlers.
    
    Each line in the recipe is the combination of a bag name and a filter
    string. This implementation uses a list of tuples.
    
    In common usage a recipe contains only strings representing bags
    and filters, but for the sake of easy testing, the bag argument
    can be a Bag object.
    
    A Recipe has a Policy which can be used to control access to the Recipe.
    
    Inherits from RecipeModel (data attributes) and RecipeOperations (methods).
    """

    def __init__(self, name: str = '', desc: str = ''):
        """
        Initialize a RecipeEntity.
        
        Args:
            name: The unique name of the recipe
            desc: Description of the recipe
        """
        super().__init__()
        self.name = name
        self.desc = desc
        self._recipe = []
        # Import here to avoid circular imports
        from tiddlymicroweb.infrastructure.policy.entity import PolicyEntity
        self.policy = PolicyEntity()

    def set_recipe(self, recipe_list: list) -> None:  # type: ignore[override]
        """
        Set the contents of the recipe list.
        
        Args:
            recipe_list: A list of recipe entries (each entry is typically a list/tuple
                        containing bag name and filter string)
        """
        self._recipe = recipe_list

    def get_recipe(self, template: dict | None = None) -> list:  # type: ignore[override]
        """
        Return the recipe list, as a list of tuple pairs.
        
        If a template is provided, process template variables in the recipe.
        Template variables can be in the form:
        - {{ variable }} - replaced with template[variable]
        - {{ variable:default }} - replaced with template[variable] or default
        
        Args:
            template: Optional template dict for variable substitution
            
        Returns:
            A list of recipe entries with template variables processed
        """
        our_list = self._recipe
        real_list = []

        # If no template is provided the below
        # will fail over to not doing template
        # processing. Which is what we want.

        for entry in our_list:
            new_entry = []
            for item in entry:
                value = None
                try:
                    match = RECIPE_TEMPLATE_DEFAULT_RE.search(item)
                    if match:
                        keyname = match.group(1)
                        default = match.group(2)
                        try:
                            if template is not None:
                                value = template[keyname]
                        except KeyError:
                            value = default
                    match = RECIPE_TEMPLATE_RE.search(item)
                    if match:
                        keyname = match.group(1)
                        if template is not None:
                            value = template[keyname]
                    if value:
                        value = re.sub(r'{{ [\w:]+ }}', value, item)
                        new_entry.append(value)
                    else:
                        new_entry.append(item)
                except TypeError:  # item is not a string
                    new_entry.append(item)

            real_list.append(new_entry)

        return real_list
