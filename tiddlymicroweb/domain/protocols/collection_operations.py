from typing import Protocol


class CollectionOperations(Protocol):
    def add(self, thing):
        """
        Add an item to the container, updating the digest and
        modified information.
        """
        ...

    def hexdigest(self):
        """
        Return the current hex representation of the hash digest of this
        collection.
        """
        ...
