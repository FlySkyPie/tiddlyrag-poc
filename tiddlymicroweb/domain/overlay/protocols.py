"""
control provides routines which integrate the basic :py:mod:`model classes
<tiddlyweb.model>` with the rest of the system. The model classes are
intentionally simple. The methods here act as controllers on those classes.

These are primarily related to handling :py:class:`recipes
<tiddlyweb.model.recipe.Recipe>`.
"""

from typing import Protocol, Any


class OverlayResolverInterface(Protocol):
    def get_tiddlers_from_recipe(self, recipe, environ=None) -> Any:
        """
        Return the list of tiddlers that result from processing the ``recipe``.

        This list of tiddlers is unique by title with tiddlers later in the
        recipe taking precedence over those earlier in the recipe.

        The tiddlers returned are empty objects (i.e. not loaded from the
        :py:mod:`store <tiddlyweb.store>`).
        """
        ...

    def determine_bag_from_recipe(self, recipe, tiddler, environ=None) -> Any:
        """
        Given a ``recipe`` and a ``tiddler`` determine the :py:class:`bag
        <tiddlyweb.model.bag.Bag>` in which this :py:class:`tiddler
        <tiddlyweb.model.tiddler.Tiddler>` can be found. This is different from
        :py:func:`determine_bag_for_tiddler`. That one finds the bag the tiddler
        *could* be in. This is the bag the tiddler *is* in.

        This is done by reversing the recipe's list, and filtering each bag
        according to any :py:mod:`filters <tiddlyweb.filters>` present. The
        resulting tiddlers are checked.

        If an ``indexer`` is configured use the index to determine if a tiddler
        exists in a bag.
        """
        ...

    def readable_tiddlers_by_bag(self, store, tiddlers, usersign) -> Any:
        """
        Yield those tiddlers which are readable by the current ``usersign``.
        This means, depending on the ``read`` constraint on the
        :py:class:`tiddler's <tiddlyweb.model.tiddler.Tiddler>`
        :py:class:`bag's <tiddlyweb.model.bag.Bag>` :py:class:`policy
        <tiddlyweb.model.policy.Policy>`, yield or not.
        """
        ...

    def determine_bag_for_tiddler(self, recipe, tiddler, environ=None) -> Any:
        """
        Return the :py:class:`bag <tiddlyweb.model.bag.Bag>` which this
        :py:class:`tiddler <tiddlyweb.model.tiddler.Tiddler>` would be in
        if we were to save it to the named :py:class:`recipe
        <tiddlyweb.model.recipe.Recipe>` rather than to a bag.

        This is done reversing the recipe list and seeing if the
        tiddler passes the constraint of the bag and its associated
        :py:mod:`filter <tiddlyweb.filters>`. If bag+filter is true,
        return that bag.
        """
        ...

    def get_tiddlers_from_bag(self, bag) -> Any:
        """
        Yield the individual :py:class:`tiddlers <tiddlyweb.model.tiddler.Tiddler>`
        that are in a :py:class:`bag <tiddlyweb.model.bag.Bag>`.

        The tiddlers return are empty objects that have not been loaded from
        the :py:class:`store <tiddlyweb.store.Store>`.

        Rarely used, see :py:func:`tiddlyweb.store.Store.list_bag_tiddlers`.
        """
        ...

    def filter_tiddlers(self, tiddlers, filters, environ=None) -> Any:
        """
        Return a generator of tiddlers resulting from filtering the provided
        iterator of tiddlers by the provided :py:mod:`filters <tiddlyweb.filters>`.

        If filters is a string, it will be :py:func:`parsed for filters
        <tiddlyweb.filters.parse_for_filters>`.
        """
        ...

    def recipe_template(self, environ) -> Any:
        """
        Provide a means to specify custom ``{{ key }}`` values in
        :py:class:`recipes <tiddlyweb.model.recipe.Recipe>` which are then
        replaced with the value specified in
        ``environ['tiddlyweb.recipe_template']``.

        This allows recipes to be dynamic in the face of conditions in the
        current request.
        """
        ...
