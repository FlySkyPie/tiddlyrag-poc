from typing import Any

from .collection import CollectionEntity


class ContainerEntity(CollectionEntity):
    """
    A collection of things which have a ``name`` attribute.

    In TiddlyWeb this is for lists of :py:class:`bags
    <tiddlyweb.model.bag.Bag>` and :py:class:`recipes
    <tiddlyweb.model.recipe.Recipe>`.
    """

    def _update_digest(self, thing: Any):
        """
        Update the digest with this thing's ``name``.
        """
        self._digest.update(thing.name.encode("utf-8"))
