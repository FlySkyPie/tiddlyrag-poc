"""
Bag model - Anemic Domain Model (data only, no methods).
"""
from dataclasses import dataclass, field
from .policy import PolicyModel


@dataclass
class BagModel:
    """
    A Bag is a virtual container for Tiddlers.
    
    Attributes:
        name: The unique name of the bag
        desc: Description of the bag
        policy: Policy controlling access to the bag
        store: Reference to the store (for persistence)
    """
    name: str = ''
    desc: str = ''
    policy: PolicyModel = field(default_factory=PolicyModel)
    store: object = None  # Reference to Store object
