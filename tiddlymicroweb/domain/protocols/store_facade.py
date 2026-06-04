from typing import Protocol, overload, Any, NewType

# Dummy for now
Bag = NewType("Bag", object)
Tiddler = NewType("Tiddler", object)
Recipe = NewType("Recipe", object)
User = NewType("User", object)


class StoreFacadeInterface(Protocol):
    @overload
    def get(self, thing: Bag) -> Bag: ...

    @overload
    def get(self, thing: Tiddler) -> Tiddler: ...

    @overload
    def get(self, thing: Recipe) -> Recipe: ...

    @overload
    def get(self, thing: User) -> User: ...

    @overload
    def delete(self, thing: Bag) -> Bag: ...

    @overload
    def delete(self, thing: Tiddler) -> Tiddler: ...

    @overload
    def delete(self, thing: Recipe) -> Recipe: ...

    @overload
    def delete(self, thing: User) -> User: ...

    @overload
    def put(self, thing: Bag) -> Bag: ...

    @overload
    def put(self, thing: Tiddler) -> Tiddler: ...

    @overload
    def put(self, thing: Recipe) -> Recipe: ...

    @overload
    def put(self, thing: User) -> User: ...