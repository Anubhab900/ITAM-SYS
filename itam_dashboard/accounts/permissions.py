from rest_framework.permissions import BasePermission


class ModelPermission(BasePermission):
    """
    Checks Django model permissions based on
    the current DRF ViewSet action.
    """

    permission_map = {
        "list": "view",
        "retrieve": "view",
        "create": "add",
        "update": "change",
        "partial_update": "change",
        "destroy": "delete",
    }

    def has_permission(self, request, view):

        # User must be logged in
        if not request.user or not request.user.is_authenticated:
            return False

        # Get the ViewSet's model
        queryset = getattr(view, "queryset", None)

        if queryset is None:
            return False

        model = queryset.model

        # Get DRF action
        action = getattr(view, "action", None)

        permission_type = self.permission_map.get(action)

        if permission_type is None:
            return False

        permission_codename = (
            f"{permission_type}_{model._meta.model_name}"
        )

        permission_name = (
            f"{model._meta.app_label}.{permission_codename}"
        )

        return request.user.has_perm(permission_name)


class IsAdmin(BasePermission):
    """
    Allows access only to Admin users
    or Django superusers.
    """

    def has_permission(self, request, view):

        if not request.user or not request.user.is_authenticated:
            return False

        if request.user.is_superuser:
            return True

        return request.user.groups.filter(
            name="Admin"
        ).exists()


class IsManager(BasePermission):
    """
    Allows access to Manager and Admin users.
    """

    def has_permission(self, request, view):

        if not request.user or not request.user.is_authenticated:
            return False

        if request.user.is_superuser:
            return True

        return request.user.groups.filter(
            name__in=["Admin", "Manager"]
        ).exists()


class IsUser(BasePermission):
    """
    Allows access to any authenticated user.
    """

    def has_permission(self, request, view):

        return bool(
            request.user
            and request.user.is_authenticated
        )

