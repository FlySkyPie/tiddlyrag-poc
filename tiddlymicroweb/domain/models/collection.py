"""
Collection model - Anemic Domain Model (data only, no methods).
"""
from dataclasses import dataclass, field
from .tiddler import TiddlerModel


@dataclass
class CollectionModel:
    """
    Base class for all collections.
    
    Attributes:
        title: The title of the collection
        modified: Last modified timestamp
        link: Link associated with the collection
        _container: Internal list of items
    """
    title: str = ''
    modified: str = '0'
    link: str = ''
    _container: list = field(default_factory=list)


@dataclass
class ContainerModel(CollectionModel):
    """
    A collection of things which have a ``name`` attribute.
    For lists of Bags and Recipes.
    """
    pass


@dataclass
class TiddlersModel(CollectionModel):
    """
    A Collection specifically for Tiddlers.
    
    Attributes:
        is_revisions: Whether this is a revisions collection
        is_search: Whether this is a search result
        bag: The bag name if applicable
        recipe: The recipe name if applicable
        store: Reference to the Store object
    """
    is_revisions: bool = False
    is_search: bool = False
    bag: str | None = None
    recipe: str | None = None
    store: object = None  # Reference to Store object
