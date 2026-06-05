from typing import Protocol


class UrlHelperInterface(Protocol):
    def server_base_url(self, environ) -> str:
        """
        Using information in :py:mod:`tiddlyweb.config`, construct
        the base URL of the server, without the trailing ``/``.
        """
        raise NotImplementedError

    def server_host_url(self, environ) -> str:
        """
        Generate the scheme and host portion of our server url.
        """
        raise NotImplementedError

    def bag_url(self, environ, bag, full=True) -> str:
        """
        Construct a URL for a :py:class:`bag <tiddlyweb.model.bag.Bag>`.
        """
        raise NotImplementedError

    def tiddler_url(self, environ, tiddler, container="bags", full=True) -> str:
        """
        Construct a URL for a :py:class:`tiddler
        <tiddlyweb.model.tiddler.Tiddler>`.
        """
        raise NotImplementedError

    def recipe_url(self, environ, recipe, full=True):
        """
        Construct a URL for a :py:class:`recipe <tiddlyweb.model.recipe.Recipe>`.
        """
        raise NotImplementedError
