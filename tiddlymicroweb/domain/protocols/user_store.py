"""
User Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for user storage implementations.
"""

from typing import Protocol, Any
from abc import abstractmethod


class UserStoreInterface(Protocol):
    """
    Interface for storing and retrieving users.

    Users are entities that can own bags and have authentication info.
    """

    @abstractmethod
    def list_users(self) -> Any:
        """
        Retrieve a list of all user objects in the system.
        """
        raise NotImplementedError
