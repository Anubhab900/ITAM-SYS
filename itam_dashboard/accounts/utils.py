def get_user_role(user):

    group= user.groups.first()

    if group:
        return group.name

    return None

def has_role(user, role):

    return user.groups.filter(
        name=role
    ).exists()



def is_admin(user):

    return has_role(
        user,
        "Admin"
    )


def is_manager(user):

    return has_role(
        user,
        "Manager"
    )

def is_User(user):
    return has_role(user,"User")

