from tiddlymicroweb.domain.models.bag import BagModel
from tiddlymicroweb.infrastructure.policy.entity import PolicyEntity


class BagEntity(BagModel):
    def __init__(self, name, desc=""):
        self.name = name
        self.desc = desc
        self.policy = PolicyEntity()
