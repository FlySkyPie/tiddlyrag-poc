from typing import Protocol
from abc import abstractmethod


class CollectionOperations(Protocol):
    @abstractmethod
    def add(self, thing):
        """
        Add an item to the container, updating the digest and
        modified information.
        """
        raise NotImplementedError

    @abstractmethod
    def hexdigest(self):
        """
        Return the current hex representation of the hash digest of this
        collection.
        """
        raise NotImplementedError
