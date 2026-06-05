from typing import Protocol, Any
from abc import abstractmethod


class EntityRetrievorInterface(Protocol):

    @abstractmethod
    def get_entity(self, entity) -> Any:
        """
        Load the provided entity from the store if it has not already
        been loaded. If it can't be found, still return the same entity,
        just keep it empty.

        This works for tiddlers, bags and recipes. Not users!
        """
        raise NotImplementedError
