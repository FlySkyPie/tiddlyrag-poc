"""
User model - Anemic Domain Model (data only, no methods).
"""
from dataclasses import dataclass, field


@dataclass
class UserModel:
    """
    A simple representation of a user.
    
    Attributes:
        usersign: The username of the user
        note: Optional note about the user
        roles: Set of roles the user has
        _password: The hashed password (private)
    """
    usersign: str = ''
    note: str | None = None
    roles: set = field(default_factory=set)
    _password: str | None = None  # Hashed password
