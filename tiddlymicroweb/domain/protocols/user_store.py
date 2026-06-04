"""
User Store Interface Protocol for TiddlyMicroWeb.

This module defines the Protocol interface for user storage implementations.
"""

from typing import Protocol, Any, Optional


class UserStoreInterface(Protocol):
    """
    Interface for storing and retrieving users.
    
    Users are entities that can own bags and have authentication info.
    """

    def user_delete(self, user: Any) -> None:
        """
        Delete user from the store.
        """
        ...

    def user_get(self, user: Any) -> None:
        """
        Get user from the store.
        """
        ...

    def user_put(self, user: Any) -> None:
        """
        Put user into the store.
        """
        ...

    def list_users(self) -> Any:
        """
        Retrieve a list of all user objects in the system.
        """
        ...
