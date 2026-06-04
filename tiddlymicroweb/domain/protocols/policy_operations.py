"""
Policy Operations Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for operations on PolicyModel,
based on the legacy TiddlyWeb Policy model methods.

The legacy Policy model was anemic (data only), so this protocol defines
the operations that can be performed on PolicyModel instances.
"""

from typing import Protocol
from abc import abstractmethod

from tiddlymicroweb.domain.models.policy import PolicyModel


class PolicyOperations(Protocol):
    """
    Interface for operations on PolicyModel.
    
    These operations correspond to methods from the legacy TiddlyWeb Policy model.
    """

    @abstractmethod
    def allows(self, policy: PolicyModel, usersign: dict, constraint: str) -> bool:
        """
        Check if a user is allowed to perform an action.
        
        Args:
            policy: The policy to check against
            usersign: A dict with 'name' and 'roles' keys
            constraint: The action to check (read, write, create, delete, manage, accept)
            
        Returns:
            True if the user is allowed
            
        Raises:
            ForbiddenError: If the user is not allowed
            UserRequiredError: If a real user is required but not provided
        """
        raise NotImplementedError

    @abstractmethod
    def user_perms(self, policy: PolicyModel, usersign: dict) -> list[str]:
        """
        Get a list of permissions the user has.
        
        Args:
            policy: The policy to check against
            usersign: A dict with 'name' and 'roles' keys
            
        Returns:
            A list of permission names the user has
        """
        raise NotImplementedError
