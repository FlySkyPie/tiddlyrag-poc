from tiddlymicroweb.domain.models.tiddler import TiddlerModel
from tiddlymicroweb.domain.protocols.tiddler_operations import TiddlerOperations


class TiddlerEntity(TiddlerModel, TiddlerOperations):
    pass
