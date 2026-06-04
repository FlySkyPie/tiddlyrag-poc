from dataclasses import dataclass, field

from tiddlymicroweb.domain.models.bag import BagModel
from tiddlymicroweb.infrastructure.policy.entity import PolicyEntity

@dataclass
class BagEntity(BagModel[PolicyEntity]):
    policy: PolicyEntity = field(default_factory=PolicyEntity)

