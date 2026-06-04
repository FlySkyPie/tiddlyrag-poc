class StoreError(IOError):
    """
    Base Exception for Store Exceptions.
    """
    def __str__(self):
        # self.args may or may not be a string, and when that
        # is the case is proving rather difficult to tell between
        # minor and micro versions of Python. woot!
        # So here we do some extra work.
        message = []
        for arg in self.args:
            if isinstance(arg, str):
                message.append(arg)
        return ' '.join(message)


class StoreMethodNotImplemented(StoreError):
    """
    A :py:class:`tiddlyweb.stores.StorageInterface` does not implement
    this method.
    """
    pass


class NoBagError(StoreError):
    """
    No :py:class:`tiddlyweb.model.bag.Bag` was found.
    """
    pass


class NoRecipeError(StoreError):
    """
    No :py:class:`tiddlyweb.model.recipe.Recipe` was found.
    """
    pass


class NoTiddlerError(StoreError):
    """
    No :py:class:`tiddlyweb.model.tiddler.Tiddler` was found.
    """
    pass


class NoUserError(StoreError):
    """
    No :py:class:`tiddlyweb.model.user.User` was found.
    """
    pass


class StoreLockError(StoreError):
    """
    This process was unable to get a lock on the store.
    """
    pass


class StoreEncodingError(StoreError):
    """
    Something about an entity made it impossible to be encoded to the
    form required by the store.
    """
    pass
