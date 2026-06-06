"""
A :py:mod:`filter <tiddlyweb.filters>` type to sort a collection of
entities by some attribute. The syntax is::

    sort=attribute   # sort ascending
    sort=-attribute  # sort descending

Atribute is either a real entity attribute or a key in
``ATTRIBUTE_SORT_KEY`` that has as its value a function used to generate a
key to pass to the sort. ``ATTRIBUTE_SORT_KEY`` can be extended by plugins.
"""

from ..protocols.entity_retrievor import EntityRetrievorInterface


class SortFilter:
    def __init__(self, retrievor: EntityRetrievorInterface) -> None:
        self.retrievor = retrievor

    def date_to_canonical(self, datestring):
        """
        Take a (TiddlyWiki-style) string of 14 or less digits and turn it
        into 14 digits for the sake of comparing entity dates.
        """
        return datestring.ljust(14, "0")

    def as_int(self, attribute):
        """
        Treat attribute as ``int`` if it looks like one.
        """
        try:
            return int(attribute)
        except ValueError:
            return attribute

    @property
    def ATTRIBUTE_SORT_KEY(self):
        date_to_canonical = lambda datestring: self.date_to_canonical(datestring)
        as_int = lambda attribute: self.as_int(attribute)

        return {
            "modified": date_to_canonical,
            "created": date_to_canonical,
            "revision": as_int,
        }

    def sort_parse(self, attribute):
        """
        Create a function which will sort a collection of entities.
        """
        if attribute.startswith("-"):
            attribute = attribute.replace("-", "", 1)

            def sorter(entities, indexable=False, environ=None):
                return self.sort_by_attribute(
                    attribute,
                    entities,
                    reverse=True,
                )

        else:

            def sorter(entities, indexable=False, environ=None):
                return self.sort_by_attribute(
                    attribute,
                    entities,
                )

        return sorter

    def sort_by_attribute(self, attribute, entities, reverse=False):
        """
        Sort a group of entities by some attribute.
        Inspect ``ATTRIBUTE_SORT_KEY`` to see if there is a special
        function by which we should generate the value for this
        attribute.
        """

        func = self.ATTRIBUTE_SORT_KEY.get(attribute, lambda x: x.lower())

        def key_gen(entity):
            """
            Reify the attribute needed for sorting. If the entity
            has not already been loaded from the store, do so.
            """
            stored_entity = self.retrievor.get_entity(entity)
            try:
                return func(getattr(stored_entity, attribute))
            except AttributeError as attribute_exc:
                try:
                    return func(stored_entity.fields[attribute])
                except (AttributeError, KeyError) as exc:
                    raise AttributeError(
                        "on %s, no attribute: %s, %s, %s"
                        % (stored_entity, attribute, attribute_exc, exc)
                    )

        return (entity for entity in sorted(entities, key=key_gen, reverse=reverse))
