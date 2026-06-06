from typing import Any
from hashlib import sha1

from tiddlymicroweb.domain.models.collection import CollectionModel
from tiddlymicroweb.domain.protocols.collection_operations import CollectionOperations


class CollectionEntity(CollectionModel, CollectionOperations):
    """
    Base class for all collections.

    Can be used directly for general collections if required.

    A collection acts as generator, yielding one of its contents when
    iterated.
    """

    def __init__(self, title=""):
        self._digest = sha1("".encode("UTF-8"))
        self.modified = "0"
        self.title = title
        self.link = ""
        self._container = []

    def __contains__(self, item):
        return item in self._container

    def add(self, thing: Any):
        """
        Add an item to the container, updating the digest and
        modified information.
        """
        self._update_digest(thing)
        self._container.append(thing)
        try:
            modified_string = str(thing.modified)
            modified_string = modified_string.ljust(14, "0")
            if modified_string > self.modified:
                self.modified = modified_string
        except AttributeError:
            pass

    def _update_digest(self, thing: Any):
        """
        Update the digest with this thing.
        """
        self._digest.update(thing.encode("utf-8"))

    def hexdigest(self):
        """
        Return the current hex representation of the hash digest of this
        collection.
        """
        return self._digest.hexdigest()

    def __iter__(self):
        """
        Generate the items in this container.
        """
        for thing in self._container:
            yield thing
