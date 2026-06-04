"""
Policy model - Anemic Domain Model (data only, no methods).
"""
from dataclasses import dataclass, field


@dataclass
class PermissionsError(Exception):
    """Base class for Policy violations."""
    pass


@dataclass
class ForbiddenError(PermissionsError):
    """The provided user cannot do this action."""
    pass


@dataclass
class UserRequiredError(PermissionsError):
    """To do this action a user is required."""
    pass


@dataclass
class PolicyModel:
    """
    A container for information about the constraints on a Bag or Recipe.
    
    Attributes:
        owner: The owner of the entity
        read: List of users/roles allowed to read
        write: List of users/roles allowed to write
        create: List of users/roles allowed to create
        delete: List of users/roles allowed to delete
        manage: List of users/roles allowed to manage
        accept: List of users/roles allowed to accept without validation
    """
    owner: str | None = None
    read: list = field(default_factory=list)
    write: list = field(default_factory=list)
    create: list = field(default_factory=list)
    delete: list = field(default_factory=list)
    manage: list = field(default_factory=list)
    accept: list = field(default_factory=list)
