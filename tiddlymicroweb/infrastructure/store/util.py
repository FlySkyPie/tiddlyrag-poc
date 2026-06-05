from .errors import StoreError


class StoreUtil:
    @staticmethod
    def get_entity(entity, store):
        """
        Load the provided entity from the store if it has not already
        been loaded. If it can't be found, still return the same entity,
        just keep it empty.

        This works for tiddlers, bags and recipes. Not users!
        """
        if store and not entity.store:
            try:
                try:
                    stored_entity = entity.__class__(entity.title, entity.bag)
                    if entity.revision:
                        stored_entity.revision = entity.revision
                except AttributeError:
                    stored_entity = entity.__class__(entity.name)
                stored_entity = store.get(stored_entity)
            except (AttributeError, StoreError):
                stored_entity = entity
        else:
            stored_entity = entity
        return stored_entity
