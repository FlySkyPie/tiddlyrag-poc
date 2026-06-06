from typing import Protocol, overload
from abc import abstractmethod

from ..models.bag import BagModel as Bag
from ..models.tiddler import TiddlerModel as Tiddler
from ..models.recipe import RecipeModel as Recipe
from ..models.user import UserModel as User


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
