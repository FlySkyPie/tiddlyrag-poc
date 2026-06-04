"""
User Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for user storage implementations.
"""

from typing import Protocol, Any


class UserStoreInterface(Protocol):
    """
    Interface for storing and retrieving users.

    Users are entities that can own bags and have authentication info.
    """

    def list_users(self) -> Any:
        """
        Retrieve a list of all user objects in the system.
        """
        ...
