"""
A :py:mod:`filter <tiddlyweb.filters>` type for selecting only some
entities, usually :py:class:`tiddlers <tiddlyweb.model.tiddler.Tiddler>`,
from a collection of entities, usually by an attribute of the tiddlers.

The syntax is::

    select=attribute:value    # attribute is value
    select=attribute:!value   # attribute is not value
    select=attribute:>value   # attribute is greater than value
    select=attribute:<value   # attribute is less than value

``ATTRIBUTE_SELECTOR`` is checked for a function which returns ``True``
or ``False`` for whether the provided value matches for the entity being
tested. The default case is lower case string equality. Other functions
may be provided by plugins. Attributes may be virtual, i.e. not real
attributes on entity. For example we can check for the presence of a
tag in a tiddlers tags attribute with::

    select=tag:tagvalue

An attribute function takes an entity, an attribute name and a value.
It may then do anything it wants with it, and must return ``True`` or
``False``.

* ``!`` negates a selection, getting all those entities that don't match.
* ``>`` gets those entities that sort greater than the value.
* ``<`` gets those entities that sort less than the value.

When doing sorting ``ATTRIBUTE_SORT_KEY`` is consulted to canonicalize the
value. See :py:mod:`tiddlyweb.filters.sort`.
"""

from typing import Any
from operator import gt, lt

from ..protocols.entity_retrievor import EntityRetrievorInterface
from .sort import SortFilter


class SelectFilter:
    ATTRIBUTE_SELECTOR: dict[str, Any]

    def __init__(self, retrievor: EntityRetrievorInterface) -> None:
        self.retrievor = retrievor
        self._sortFilter = SortFilter(retrievor)

        tag_in_tags = lambda entity, attribute, value: self.tag_in_tags(
            entity, attribute, value
        )
        text_in_text = lambda entity, attribute, value: self.text_in_text(
            entity, attribute, value
        )
        field_in_fields = lambda entity, attribute, value: self.field_in_fields(
            entity, attribute, value
        )
        bag_in_recipe = lambda entity, attribute, value: self.bag_in_recipe(
            entity, attribute, value
        )

        self.ATTRIBUTE_SELECTOR = {
            "tag": tag_in_tags,
            "text": text_in_text,
            "field": field_in_fields,
            "rbag": bag_in_recipe,
        }

    def select_parse(self, command):
        """
        Parse a select :py:mod:`filter <tiddlyweb.filters>` string into
        attributes and arguments and return a function (for later use)
        which will do the selecting.
        """
        attribute, args = command.split(":", 1)

        if args.startswith("!"):
            args = args.replace("!", "", 1)

            def negate_selector(entities, indexable=False, environ=None):
                """
                Perform a negated select: match when attribute and value are not
                equal.
                """
                return self.select_by_attribute(
                    attribute, args, entities, negate=True, environ=environ
                )

            selector = negate_selector

        elif args.startswith("<"):
            args = args.replace("<", "", 1)

            def less_than_selector(entities, indexable=False, environ=None):
                """
                Perform a less than select: match when attribute is less than
                value.
                """
                return self.select_relative_attribute(
                    attribute,
                    args,
                    entities,
                    lesser=True,
                )

            selector = less_than_selector

        elif args.startswith(">"):
            args = args.replace(">", "", 1)

            def greater_than_selector(entities, indexable=False, environ=None):
                """
                Perform a greater than select: match when attribute is greater than
                value.
                """
                return self.select_relative_attribute(
                    attribute,
                    args,
                    entities,
                    greater=True,
                )

            selector = greater_than_selector

        else:

            def default_selector(entities, indexable=False, environ=None):
                """
                Perform a match select: match when attribute is equal the value.
                """
                if environ is None:
                    environ = {}
                return self.select_by_attribute(
                    attribute, args, entities, indexable=indexable, environ=environ
                )

            selector = default_selector

        return selector

    def bag_in_recipe(self, entity, attribute, value):
        """
        Return ``True`` if the named :py:class:`bag <tiddlyweb.model.bag.Bag>`
        is in the :py:class:`recipe <tiddlyweb.model.recipe.Recipe>`.
        """
        bags = [bag for bag, _ in entity.get_recipe()]
        return value in bags

    def field_in_fields(self, entity, attribute, value):
        """
        Return ``True`` if the entity has the named field.
        """
        return value in entity.fields

    def tag_in_tags(self, entity, attribute, value):
        """
        Return ``True`` if the provided entity has a tag of value in its
        tag list.
        """
        return value in entity.tags

    def text_in_text(self, entity, attribute, value):
        """
        Return ``True`` if the provided entity has the string provided in
        ``value`` within its text attribute.
        """
        try:
            return value.lower() in entity.text.lower()
        except (UnicodeDecodeError, TypeError):
            # Binary tiddler
            return False

    def default_func(self, entity, attribute, value):
        """
        Look in the entity for an attribute with the provided value.
        First real object attributes are checked, then, if available,
        extended fields. If neither of these are present, return ``False``.
        """
        try:
            return getattr(entity, attribute) == value
        except AttributeError:
            try:
                return entity.fields[attribute] == value
            except (AttributeError, KeyError):
                return False

    def select_by_attribute(
        self, attribute, value, entities, negate=False, indexable=None, environ=None
    ):
        """
        Select entities where value of ``attribute`` matches the provide value.

        If ``negate`` is ``True``, get those that don't match.
        """
        if environ is None:
            environ = {}

        indexer = environ.get("tiddlyweb.config", {}).get("indexer", None)
        if indexable and indexer:
            # If there is an exception, just let it raise.
            imported_module = __import__(indexer, {}, {}, ["index_query"])
            # dict keys may not be unicode
            kwords = {str(attribute): value, "bag": indexable.name}
            return imported_module.index_query(environ, **kwords)
        else:
            select = self.ATTRIBUTE_SELECTOR.get(attribute, self.default_func)

            def _posfilter(entity):
                """
                Return True if the entity's attribute matches value.
                """
                stored_entity = self.retrievor.get_entity(entity)
                return select(stored_entity, attribute, value)

            if negate:

                def _negfilter(entity):
                    """
                    Return True if the entity's attribute does not match value.
                    """
                    return not _posfilter(entity)

                _filter = _negfilter
            else:
                _filter = _posfilter

            return filter(_filter, entities)

    def select_relative_attribute(
        self, attribute, value, entities, greater=False, lesser=False
    ):
        """
        Select entities that sort greater or less than the provided ``value``
        for the provided ``attribute``.
        """

        def normalize_value(value):
            """lower case the value if it is a string"""
            try:
                return value.lower()
            except AttributeError:
                return value

        func = self._sortFilter.ATTRIBUTE_SORT_KEY.get(attribute, normalize_value)

        if greater:
            comparator = gt
        elif lesser:
            comparator = lt
        else:
            comparator = lambda x, y: True  # noqa

        def _select(entity):
            """
            Return true if entity's attribute is < or > (depending on
            comparator) the value in the filter.
            """
            stored_entity = self.retrievor.get_entity(entity)
            if hasattr(stored_entity, "fields"):
                return comparator(
                    func(
                        getattr(
                            stored_entity,
                            attribute,
                            stored_entity.fields.get(attribute, ""),
                        )
                    ),
                    func(value),
                )
            else:
                return comparator(
                    func(getattr(stored_entity, attribute, None)), func(value)
                )

        return filter(_select, entities)
