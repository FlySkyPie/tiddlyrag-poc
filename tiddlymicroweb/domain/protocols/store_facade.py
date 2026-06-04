from typing import Protocol, overload, Any, NewType
from abc import abstractmethod

# Dummy for now
Bag = NewType("Bag", object)
Tiddler = NewType("Tiddler", object)
Recipe = NewType("Recipe", object)
User = NewType("User", object)


class StoreFacadeInterface(Protocol):
    @abstractmethod
    @overload
    def get(self, thing: Bag) -> Bag: ...

    @abstractmethod
    @overload
    def get(self, thing: Tiddler) -> Tiddler: ...

    @abstractmethod
    @overload
    def get(self, thing: Recipe) -> Recipe: ...

    @abstractmethod
    @overload
    def get(self, thing: User) -> User: ...

    @abstractmethod
    @overload
    def delete(self, thing: Bag) -> Bag: ...

    @abstractmethod
    @overload
    def delete(self, thing: Tiddler) -> Tiddler: ...

    @abstractmethod
    @overload
    def delete(self, thing: Recipe) -> Recipe: ...

    @abstractmethod
    @overload
    def delete(self, thing: User) -> User: ...

    @abstractmethod
    @overload
    def put(self, thing: Bag) -> Bag: ...

    @abstractmethod
    @overload
    def put(self, thing: Tiddler) -> Tiddler: ...

    @abstractmethod
    @overload
    def put(self, thing: Recipe) -> Recipe: ...

    @abstractmethod
    @overload
    def put(self, thing: User) -> User: ...