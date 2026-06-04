"""
Tiddler model - Anemic Domain Model (data only, no methods).
"""
from dataclasses import dataclass, field
from datetime import datetime


def current_timestring() -> str:
    """
    Translate the current UTC time into a TiddlyWiki conformant timestring.
    """
    time_object = datetime.utcnow()
    return time_object.strftime('%Y%m%d%H%M%S')


@dataclass
class TiddlerModel:
    """
    The primary content object in the TiddlyWiki and TiddlyWeb universe,
    representing a distinct piece of content.
    
    Attributes:
        title: The name of the tiddler (required)
        bag: The name of the bag in which this tiddler exists
        recipe: The name of the recipe in which this tiddler exists
        store: Reference to the Store object which retrieved this tiddler
        creator: The creator of this tiddler
        created: When this tiddler was created
        modifier: A string representing who changed this tiddler
        modified: When this tiddler was last changed
        tags: A list of strings that describe the tiddler
        fields: An arbitrary dictionary of extended (custom) fields
        type: The content type of the tiddler
        text: The contents of the tiddler
        revision: The revision of this tiddler
    """
    title: str = ''
    bag: str | None = None
    recipe: str | None = None
    store: object = None  # Reference to Store object
    
    creator: str = ''
    created: str = ''
    modifier: str | None = None
    modified: str = field(default_factory=current_timestring)
    tags: list = field(default_factory=list)
    fields: dict = field(default_factory=dict)
    type: str | None = None
    text: str = ''
    revision: int | None = None
