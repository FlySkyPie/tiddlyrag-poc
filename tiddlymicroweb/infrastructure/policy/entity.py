"""
Policy Entity - Infrastructure implementation of Policy operations.

This module provides the PolicyEntity class that combines the PolicyModel
(data) with PolicyOperations (behavior) based on the legacy TiddlyWeb Policy model.
"""

from tiddlymicroweb.domain.models.policy import PolicyModel
from tiddlymicroweb.domain.protocols.policy_operations import PolicyOperations
from tiddlymicroweb.infrastructure.policy.errors import (
    ForbiddenError,
    UserRequiredError,
)

from .entity_utils import EntityUtils

class PolicyEntity(PolicyModel, PolicyOperations):
    """
    A container for information about the constraints on a Bag or Recipe,
    with methods to check permissions.
    
    Inherits from PolicyModel (data attributes) and PolicyOperations (methods).
    """

    attributes = [u'read', u'write', u'create', u'delete', u'manage',
            u'accept', u'owner']

    def allows(self, usersign: dict, constraint: str) -> bool:
        """
        Is the user encapsulated by the ``usersign`` dict allowed to
        perform the action described by ``constraint``. If so, return
        True. If not raise a UserRequiredError (if the user is GUEST)
        or ForbiddenError exception.

        The dict has a ``name`` key with a string value which is a
        ``username`` and a ``roles`` key with a list of roles as its value.
        Either may match in the constraint.

        Args:
            usersign: A dict with 'name' and 'roles' keys
            constraint: The action to check (read, write, create, delete, manage, accept)
            
        Returns:
            True if the user is allowed
            
        Raises:
            ForbiddenError: If the user is not allowed
            UserRequiredError: If a real user is required but not provided
        """
        try:
            roles = usersign['roles']
        except KeyError:
            roles = []
        username = usersign['name']

        info_list = getattr(self, constraint)

        if EntityUtils.no_constraint(info_list):
            return True

        user_list = [x for x in info_list if not x.startswith('R:')]

        # always reject if the constraint is NONE
        if EntityUtils.single_value_set(user_list, 'NONE'):
            raise ForbiddenError('%s may not %s' % (username, constraint))

        if EntityUtils.user_valid(username, user_list):
            return True

        role_list = [x[2:] for x in info_list if x.startswith('R:')]

        if EntityUtils.role_valid(roles, role_list):
            return True

        # if the user is set to GUEST (meaning nobody in credentials)
        # then we don't pass, and we need a user
        if username == 'GUEST':
            raise UserRequiredError('real user required to %s' % constraint)

        # we've fallen through, the user we have matches nothing
        raise ForbiddenError('%s may not %s' % (username, constraint))

    def user_perms(self, usersign: dict) -> list[str]:
        """
        For this policy return a list of constraints for which
        this usersign passes.

        Args:
            usersign: A dict with 'name' and 'roles' keys
            
        Returns:
            A list of permission names the user has
        """
        perms = ['read', 'write', 'create', 'delete']
        matched_perms = []
        for perm in perms:
            try:
                self.allows(usersign, perm)
                matched_perms.append(perm)
            except (UserRequiredError, ForbiddenError):
                pass
        return matched_perms

