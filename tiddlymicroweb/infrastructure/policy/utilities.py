from .errors import ForbiddenError, UserRequiredError
from .entity_utils import EntityUtils


class PolicyUtilities:

    @staticmethod
    def create_policy_check(environ, entity, usersign):
        """
        Determine if the user in ``usersign`` can create ``entity`` type.
        """
        try:
            entity_policy = '%s_create_policy' % entity
            policy = environ['tiddlyweb.config'][entity_policy]
        except KeyError:
            raise ForbiddenError('create policy not set for %s' % entity)

        if policy == '':
            return True

        if policy == 'ANY':
            if usersign['name'] != 'GUEST':
                return True
            else:
                raise UserRequiredError('authenticated user required to create')

        if policy == 'ADMIN':
            try:
                if 'ADMIN' in usersign['roles']:
                    return True
                else:
                    raise ForbiddenError('admin role required to create')
            except KeyError:
                raise ForbiddenError(
                        'admin role required to create, user has no roles')

        raise ForbiddenError('create access denied')

    @staticmethod
    def single_value_set(target_list, value):
        """
        Return true if this constraint has only one value and it is
        this one.
        """
        return EntityUtils.single_value_set(target_list, value)

    @staticmethod
    def no_constraint(info_list):
        """
        If there is no constraint set, then anything passes.
        """
        return EntityUtils.no_constraint(info_list)

    @staticmethod
    def role_valid(roles, role_list):
        """
        Return ``True`` if there is an intersection between the users roles
        and any roles in the constraint.
        """
        return EntityUtils.role_valid(roles, role_list)

    @staticmethod
    def user_valid(user_sign, user_list):
        """
        If the user_sign is in the constraint or the constraint value
        is ANY, return true.
        """
        return EntityUtils.user_valid(user_sign, user_list)
