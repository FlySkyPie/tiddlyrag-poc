"""
Serialize TiddlyWeb entities for the sake of taking input and sending
output.

This module provides the facade for accessing the possibly many modules
which act as serializations. It is asked by calling code to provide a
serialization for a given MIME type. Plugins may override what MIME
types are handled and by what modules. See :py:mod:`tiddlyweb.config`
for related configuration settings.
"""

from tiddlymicroweb.domain.models.bag import BagModel
from tiddlymicroweb.domain.models.tiddler import TiddlerModel
from tiddlymicroweb.domain.models.recipe import RecipeModel

from tiddlymicroweb.domain.serialization.protocols.serialization import (
    SerializationInterface,
)
from tiddlymicroweb.domain.serialization.protocols.facade import (
    SerializationFacadeInterface,
)


class SerializationFacade(SerializationFacadeInterface):
    """
    A Serializer is a facade to a Serialization which implements the
    :py:class:`tiddlyweb.serializations.SerializationInterface` to turn a
    TiddlyWeb :py:mod:`entity <tiddlyweb.model>` into a particular
    representation or vice versa.

    A Serializer can also list collections of entities in a particular
    representation.

    A single Serializer is a reusable tool which can serialize more than
    one object. You must set serializer.object after initialization and
    then again for each subsequent object being serialized.

    The following example turns the :py:class:`tiddler
    <tiddlyweb.model.tiddler.Tiddler>` into JSON and vice-versa::

        tiddler = Tiddler('cow', 'bag')
        tiddler.text = 'moo'
        serializer = Serializer('json', environ)
        serializer.object = tiddler
        json_string = serializer.to_string()
        assert '"text": "moo"' in json_string
        new_string = json_string.replace('moo', 'meow')
        serializer.from_string(new_string)
        assert tiddler.text == 'meow'

    Note that :py:meth:`to_string` and :py:meth:`from_string` operate on the
    Serializer which dispatches to a method in the SerializationInterface
    implementation based on the class of the object being serialized.
    """

    def __init__(self, serialization: SerializationInterface, environ=None):
        if environ is None:
            environ = {}
        self.object: object = None
        self.environ = environ
        self.serialization = serialization

    def __str__(self) -> str:
        if isinstance(self.object, BagModel):
            return self.serialization.bag_as(self.object)
        if isinstance(self.object, TiddlerModel):
            return self.serialization.tiddler_as(self.object)
        if isinstance(self.object, RecipeModel):
            return self.serialization.recipe_as(self.object)

        raise AttributeError(
            f"unable to find string function for unexpected type: {type(self.object).__name__}"
        )

    def to_string(self) -> str:
        """
        Provide a (usually unicode) string representation of the
        :py:class:`bag <tiddlyweb.model.bag.Bag>`, :py:class:`recipe
        <tiddlyweb.model.recipe.Recipe>` or :py:class:`tiddler
        <tiddlyweb.model.tiddler.Tiddler>` at ``self.object``.
        """
        return self.__str__()

    def from_string(self, input_string):
        """
        Turn the provided ``input_string`` into a TiddlyWeb entity object
        of the type of ``self.object``. That is: populate ``self.object``
        based on ``input_string``.
        """
        if isinstance(self.object, BagModel):
            return self.serialization.as_bag(self.object, input_string)
        if isinstance(self.object, TiddlerModel):
            return self.serialization.as_tiddler(self.object, input_string)
        if isinstance(self.object, RecipeModel):
            return self.serialization.as_recipe(self.object, input_string)

        raise AttributeError(
            f"unable to find string function for unexpected type: {type(self.object).__name__}"
        )

    def list_recipes(self, recipes):
        """
        Provide a (usually unicode) string representation of the provided
        :py:class:`recipes <tiddlyweb.model.recipe.Recipe>` in the current
        serialization.
        """
        return self.serialization.list_recipes(recipes)

    def list_bags(self, bags):
        """
        Provide a (usually unicode) string representation of the provided
        :py:class:`bags <tiddlyweb.model.bag.Bag>` in the current
        serialization.
        """
        return self.serialization.list_bags(bags)

    def list_tiddlers(self, tiddlers):
        """
        Provide a (usually unicode) string representation of the
        :py:class:`tiddlers <tiddlyweb.model.tiddler.Tiddler>` in the
        provided :py:class:`Tiddlers collection
        <tiddlyweb.model.collections.Tiddlers>`.
        """
        return self.serialization.list_tiddlers(tiddlers)
