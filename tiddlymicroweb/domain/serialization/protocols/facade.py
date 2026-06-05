from typing import Protocol
from abc import abstractmethod


class SerializationFacadeInterface(Protocol):
    @abstractmethod
    def to_string(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def from_string(self, input_string: str):
        raise NotImplementedError

    @abstractmethod
    def list_recipes(self, recipes):
        raise NotImplementedError

    @abstractmethod
    def list_bags(self, bags):
        raise NotImplementedError

    @abstractmethod
    def list_tiddlers(self, tiddlers):
        raise NotImplementedError
