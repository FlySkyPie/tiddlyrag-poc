"""
Classes representing collections of :py:class:`bags
<tiddlyweb.model.bag.Bag>`, :py:class:`recipes
<tiddlyweb.model.recipe.Recipe>` and :py:class:`tiddlers
<tiddlyweb.model.tiddler.Tiddler>`.

Because the main reason for having a collection is to send it out over
the web, the collections keep track of their last-modified time and
generate a hash suitable for use as an ETag.
"""

import logging
from typing import Protocol

from tiddlymicroweb.domain.protocols.store import StoreInterface
from tiddlymicroweb.domain.protocols.store_facade import StoreFacadeInterface
from tiddlymicroweb.domain.protocols.entity_retrievor import EntityRetrievorInterface
from tiddlymicroweb.domain.models.bag import BagModel
from tiddlymicroweb.domain.models.recipe import RecipeModel
from tiddlymicroweb.domain.models.tiddler import TiddlerModel

from ..store.errors import StoreError
from ..tiddler.entity import TiddlerEntity
from .collection import CollectionEntity


LOGGER = logging.getLogger(__name__)


class IStore(StoreInterface, StoreFacadeInterface, EntityRetrievorInterface, Protocol):
    pass


class TiddlersEntity(CollectionEntity):
    """
    A Collection specifically for :py:class:`tiddlers
    <tiddlyweb.model.tiddler.Tiddler>`.

    This differs from the base class in two ways:

    The calculation of the digest is more detailed in order to create
    stong ``ETags`` for the collection.

    When iterated, if ``store`` is set on the Collection, then a yielded
    tiddler will be loaded from the store to fill in all its attributes.
    When a tiddler is added to the collection, if it is already filled,
    a non-full copy is made and put into the collection. This is done
    to save memory and because often the data is not needed.

    If ``collections.use_memory`` is ``True`` in ``config`` then the
    full tiddler is kept in the collection. On servers with adequate
    memory this can be more efficient.
    """

    def __init__(
        self,
        title="",
        store: IStore | None = None,
        bag: BagModel | None = None,
        recipe: RecipeModel | None = None,
    ):
        super().__init__(title)
        self.is_revisions = False
        self.is_search = False
        self.bag = bag
        self.recipe = recipe
        self.store = store

    def __iter__(self):
        """
        Generate the items in this container. Since these are
        :py:class:`tiddlers <tiddlyweb.model.tiddler.Tiddler>`,
        load them if they are not loaded. If a tiddler has been removed since
        this request was started, skip it.
        """
        for tiddler in self._container:
            if not tiddler.store and self.store:
                try:
                    tiddler = self.store.get(tiddler)
                except StoreError as exc:
                    LOGGER.debug("missed tiddler in collection: %s, %s", tiddler, exc)
                    continue
            yield tiddler

    def add(self, thing: TiddlerModel):
        """
        Add a reference to the :py:class:`tiddler
        <tiddlyweb.model.tiddler.Tiddler>` to the container, updating the
        digest and modified information. If the tiddler has recently been
        deleted, resulting in a :py:class:`StoreError
        <tiddlyweb.store.StoreError>`, don't add it.
        """
        tiddler = thing
        if not tiddler.store and self.store:
            try:
                tiddler = self.store.get(tiddler)
            except StoreError as exc:
                LOGGER.debug(
                    "tried to add missing tiddler to collection: %s, %s", tiddler, exc
                )
                return

            # Legacy config design, using hardcode for now
            # mem_flag = self.store.environ["tiddlyweb.config"].get(
            #     "collections.use_memory", False
            # )
            mem_flag = False
            if not mem_flag:
                reference = TiddlerEntity(tiddler.title, tiddler.bag)
                if tiddler.revision:
                    reference.revision = tiddler.revision
                if tiddler.recipe:
                    reference.recipe = tiddler.recipe
                self._container.append(reference)
            else:
                self._container.append(tiddler)
        else:
            self._container.append(tiddler)
        self._update_digest(tiddler)
        modified_string = str(tiddler.modified)
        modified_string = modified_string.ljust(14, "0")
        if modified_string > self.modified:
            self.modified = modified_string

    def _update_digest(self, thing: TiddlerModel):
        """
        Update the digest with information from this tiddler.
        """
        tiddler = thing
        try:
            self._digest.update(tiddler.bag.encode("utf-8"))
        except AttributeError:
            pass
        self._digest.update(tiddler.title.encode("utf-8"))
        self._digest.update(str(tiddler.revision).encode("utf-8"))
