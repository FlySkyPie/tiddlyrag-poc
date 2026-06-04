class PolicyUtilities:
    @staticmethod
    def create_policy_check(environ, entity, usersign):
        """
        Determine if the user in ``usersign`` can create ``entity`` type.
        """
        pass

    @staticmethod
    def single_value_set(target_list, value):
        """
        Return true if this constraint has only one value and it is
        this one.
        """

    @staticmethod
    def no_constraint(info_list):
        """
        If there is no constraint set, then anything passes.
        """

    @staticmethod
    def role_valid(roles, role_list):
        """
        Return ``True`` if there is an intersection between the users roles
        and any roles in the constraint.
        """

    @staticmethod
    def user_valid(user_sign, user_list):
        """
        If the user_sign is in the constraint or the constraint value
        is ANY, return true.
        """
