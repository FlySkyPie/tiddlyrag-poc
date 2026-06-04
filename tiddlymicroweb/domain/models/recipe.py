"""
Recipe model - Anemic Domain Model (data only, no methods).
"""
from dataclasses import dataclass, field
from .policy import PolicyModel


@dataclass
class RecipeModel:
    """
    A Recipe is an ordered list that represents a program for creating
    a collection of Tiddlers.
    
    Attributes:
        name: The unique name of the recipe
        desc: Description of the recipe
        policy: Policy controlling access to the recipe
        store: Reference to the store (for persistence)
    """
    name: str = ''
    desc: str = ''
    policy: PolicyModel = field(default_factory=PolicyModel)
    store: object = None  # Reference to Store object
    _recipe: list = field(default_factory=list)  # Internal recipe list
