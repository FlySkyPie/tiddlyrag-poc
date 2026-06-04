"""
Bag model - Anemic Domain Model (data only, no methods).
"""

from dataclasses import dataclass, field
from typing import Generic, TypeVar

from .policy import PolicyModel


T_Policy = TypeVar("T_Policy", bound=PolicyModel)

@dataclass
class BagModel(Generic[T_Policy]):
    """
    A Bag is a virtual container for Tiddlers.

    Attributes:
        name: The unique name of the bag
        desc: Description of the bag
        policy: Policy controlling access to the bag
        store: Reference to the store (for persistence)
    """
    name: str
    policy: T_Policy
    desc: str = ""
    store: object = None  # Reference to Store object
