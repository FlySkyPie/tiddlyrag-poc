from hashlib import sha1

from tiddlymicroweb.domain.models.user import UserModel
from tiddlymicroweb.domain.protocols.user_operations import UserOperations


class UserEntity(UserModel, UserOperations):
    """
    A simple representation of a user. A user is a username, an optional
    password, an optional list of roles, and an optional note.
    """

    def __init__(self, usersign: str, note=None):
        self.usersign = str(usersign)
        self.note = note
        if self.note:
            self.note = str(self.note)
        self._password = None
        self.roles: set[str] = set()

    def add_role(self, role: str):
        """
        Add the named ``role`` (a string) to this user.
        """
        self.roles.add(str(role))

    def del_role(self, role: str):
        """
        Remove the named ``role`` (a string) from this user.
        If it is not there, do nothing.
        """
        self.roles.discard(role)

    def list_roles(self) -> list[str]:
        """
        List (as a list of strings) the roles that this
        user has.
        """
        return list(self.roles)

    def set_password(self, password: str):
        """
        Set the password for this user.
        """
        password = password.strip()
        # The null password or empty password string never auths
        if not password:
            return
        self._password = sha1(password.strip().encode("UTF-8")).hexdigest()

    def check_password(self, candidate_password: str):
        """
        Check the password for this user. Return ``True`` if correct.
        """
        if not self._password:
            return False
        crypted_thing = sha1(candidate_password.strip().encode("UTF-8")).hexdigest()
        return crypted_thing == self._password
