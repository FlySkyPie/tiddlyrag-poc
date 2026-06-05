from typing import Protocol
from abc import abstractmethod


class Serializer(Protocol):
    @abstractmethod
    def to_string(self): ...

    @abstractmethod
    def from_string(self, input_string): ...

    @abstractmethod
    def list_recipes(self, recipes): ...

    @abstractmethod
    def list_bags(self, bags): ...

    @abstractmethod
    def list_tiddlers(self, tiddlers): ...
