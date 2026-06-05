class EntityUtils:

    @staticmethod
    def single_value_set(target_list: list, value: str) -> bool:
        """
        Return true if this constraint has only one value and it is
        this one.
        """
        return len(target_list) == 1 and target_list[0] == value

    @staticmethod
    def no_constraint(info_list: list) -> bool:
        """
        If there is no constraint set, then anything passes.
        """
        try:
            if len(info_list) == 0:
                return True
        except TypeError:
            # constraint not set (weirdness in DB)
            return True

        return False

    @staticmethod
    def role_valid(roles: list, role_list: list) -> bool:
        """
        Return True if there is an intersection between the users roles
        and any roles in the constraint.
        """
        if [role for role in roles if role in role_list]:
            return True
        return False

    @staticmethod
    def user_valid(user_sign: str, user_list: list) -> bool:
        """
        If the user_sign is in the constraint or the constraint value
        is ANY, return true.
        """
        if EntityUtils.single_value_set(user_list, "ANY"):
            if user_sign != "GUEST":
                return True

        if user_sign in user_list:
            return True

        return False
