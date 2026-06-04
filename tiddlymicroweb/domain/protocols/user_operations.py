"""
User Operations Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for operations on UserModel,
based on the legacy TiddlyWeb User model methods.

The legacy User model was anemic (data only), so this protocol defines
the operations that can be performed on UserModel instances.
"""

from typing import Protocol
from abc import abstractmethod

from tiddlymicroweb.domain.models.user import UserModel


class UserOperations(Protocol):
    """
    Interface for operations on UserModel.
    
    These operations correspond to methods from the legacy TiddlyWeb User model.
    """

    @abstractmethod
    def add_role(self, user: UserModel, role: str) -> None:
        """
        Add a role to the user.
        
        Args:
            user: The user to add the role to
            role: The role string to add
        """
        raise NotImplementedError

    @abstractmethod
    def del_role(self, user: UserModel, role: str) -> None:
        """
        Remove a role from the user.
        
        If the role is not present, do nothing.
        
        Args:
            user: The user to remove the role from
            role: The role string to remove
        """
        raise NotImplementedError

    @abstractmethod
    def list_roles(self, user: UserModel) -> list[str]:
        """
        List the roles that this user has.
        
        Args:
            user: The user to list roles for
            
        Returns:
            A list of role strings
        """
        raise NotImplementedError

    @abstractmethod
    def set_password(self, user: UserModel, password: str) -> None:
        """
        Set the password for this user.
        
        The password is hashed before storage.
        
        Args:
            user: The user to set the password for
            password: The password to set
        """
        raise NotImplementedError

    @abstractmethod
    def check_password(self, user: UserModel, candidate_password: str) -> bool:
        """
        Check the password for this user.
        
        Args:
            user: The user to check the password for
            candidate_password: The password to check
            
        Returns:
            True if the password is correct
        """
        raise NotImplementedError
