"""
The primary content object in the TiddlyWiki and TiddlyWeb universe,
representing a distinct piece of content.

Based on the legacy ``tiddlyweb.model.tiddler`` module, refactored into
a clean architecture pattern where data (TiddlerModel dataclass) and
operations (TiddlerEntity) are separated.
"""

from tiddlymicroweb.domain.models.tiddler import TiddlerModel
from tiddlymicroweb.domain.protocols.tiddler_operations import TiddlerOperations
from tiddlymicroweb.infrastructure.tiddler.entity_utils import EntityUtils


class TiddlerEntity(TiddlerModel, TiddlerOperations):
    """
    The primary content object in the TiddlyWiki and TiddlyWeb universe.

    Combines data (via TiddlerModel) and operations (via TiddlerOperations
    Protocol) into a single entity.  A Tiddler has **text** and some
    associated metadata.  The text can be anything, often wikitext in
    some form, or Javascript code.

    Attributes (inherited from TiddlerModel):
        title:        The name of the tiddler (required).
        bag:          Name of the bag this tiddler lives in (optional).
        recipe:       Name of the recipe this tiddler lives in (optional).
        store:        Reference to the Store object that retrieved this tiddler.
        creator:      Creator of this tiddler (property, falls back to modifier).
        created:      When this tiddler was created (timestring).
        modifier:     Who last changed this tiddler.
        modified:     When this tiddler was last changed (timestring).
        tags:         List of tag strings.
        fields:       Arbitrary dict of extended (custom) fields.
        type:         Content type of the tiddler.
        text:         The body content of the tiddler.
        revision:     Revision identifier (store-dependent type).
    """

    #: The data members that are considered part of the tiddler's "content"
    #: (matching the legacy ``Tiddler.data_members``).
    data_members = [
        "title",
        "creator",
        "created",
        "modifier",
        "modified",
        "tags",
        "fields",
        "type",
        "text",
    ]

    #: The full set of slots including TiddlyWeb-specific metadata
    #: (matching the legacy ``Tiddler.slots``).
    slots = data_members + ["revision", "bag", "recipe", "store"]

    def __init__(self, title: str | None = None, bag: str | None = None):
        """
        Create a new TiddlerEntity.

        A ``title`` is required to create a meaningful tiddler, but
        ``None`` is accepted for compatibility with the legacy interface.

        Args:
            title: The name of the tiddler.
            bag:   The name of the bag this tiddler belongs to (optional).
        """
        # Explicitly initialise every field so we match the legacy
        # constructor behaviour exactly.
        self.title = title  # type: ignore[assignment]
        self.bag = bag

        self._creator = ""
        self.modifier = None
        self.created = ""
        self.modified = EntityUtils.current_timestring()
        self.tags = []
        self.fields = {}
        self.text = ""
        self.type = None
        self.revision = None
        self.recipe = None
        # reference to the store which 'got' us
        self.store = None

    # ------------------------------------------------------------------
    #  creator property  (matches legacy ``Tiddler.creator``)
    # ------------------------------------------------------------------

    @property
    def creator(self) -> str:  # type: ignore[override]
        """
        Get the creator of this tiddler.

        If the creator has not been explicitly set, falls back to the
        **modifier** value (matching legacy behaviour).

        Returns:
            The creator (or modifier) string.
        """
        if not self._creator:
            self._creator = self.modifier if self.modifier else ""
        return self._creator

    @creator.setter
    def creator(self, creator: str) -> None:
        """
        Set the creator of this tiddler.
        """
        self._creator = creator

    # ------------------------------------------------------------------
    #  __repr__
    # ------------------------------------------------------------------

    def __repr__(self) -> str:
        """
        Make the printed tiddler include the title so we
        can distinguish between them while debugging.

        Returns a string in the legacy format to ease
        migration::

            title<tiddlyweb.model.tiddler.Tiddler object at 0x...>
        """
        return self.title + "<tiddlyweb.model.tiddler.Tiddler object at 0x%x>" % id(self)

    # ------------------------------------------------------------------
    #  TiddlerOperations Protocol  (get_creator / set_creator)
    # ------------------------------------------------------------------

    def get_creator(self, tiddler: TiddlerModel) -> str:
        """
        Get the creator of a tiddler.

        If the tiddler's creator has not been explicitly set, returns
        its **modifier** instead (matching legacy behaviour).

        Args:
            tiddler: The tiddler to query.

        Returns:
            The creator string.
        """
        if hasattr(tiddler, "_creator"):
            if not tiddler._creator:  # type: ignore[attr-defined]
                tiddler._creator = tiddler.modifier  # type: ignore[attr-defined]
            return tiddler._creator  # type: ignore[attr-defined]
        # Plain TiddlerModel fallback
        creator = getattr(tiddler, "creator", None) or tiddler.modifier or ""
        return creator

    def set_creator(self, tiddler: TiddlerModel, creator: str) -> None:
        """
        Set the creator of a tiddler.

        Args:
            tiddler: The tiddler to modify.
            creator: The creator string to set.
        """
        if hasattr(tiddler, "_creator"):
            tiddler._creator = creator  # type: ignore[attr-defined]
        else:
            tiddler.creator = creator  # type: ignore[assignment]
