from tiddlymicroweb.domain.protocols.store import StoreInterface
from tiddlymicroweb.domain.protocols.store_facade import StoreFacadeInterface
from tiddlymicroweb.domain.store.protocol import StorageInterface

from .errors import (
    NoBagError,
    NoRecipeError,
    NoTiddlerError,
    NoUserError,
    StoreEncodingError,
    StoreError,
)


class StoreFacade(StoreInterface, StoreFacadeInterface):
    # TODO: Implement methods
    def __init__(self, store: StorageInterface):
        self.store = store
