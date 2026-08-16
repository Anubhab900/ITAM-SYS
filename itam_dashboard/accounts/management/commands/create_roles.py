from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType

from core.models import (
    Asset,
    User,
    Category,
    Assignment,
    Maintenance,
    Department,
    Location,
    Asset_Unit,
)


class Command(BaseCommand):

    help = "Create ITAM roles and assign permissions"

    def handle(self, *args, **kwargs):

        roles_permissions = {

            "Admin": {
                "models": [
                    Asset,
                    User,
                    Category,
                    Assignment,
                    Maintenance,
                    Department,
                    Location,
                    Asset_Unit,
                ],
                "permissions": [
                    "add",
                    "change",
                    "delete",
                    "view",
                ],
            },

            "Manager": {
                "models": [
                    Asset,
                    User,
                    Category,
                    Assignment,
                    Maintenance,
                ],
                "permissions": [
                    "add",
                    "change",
                    "view",
                ],
            },

            "User": {
                "models": [
                    Asset,
                    Assignment,
                ],
                "permissions": [
                    "view",
                ],
            },
        }

        for role_name, role_info in roles_permissions.items():

            group, created = Group.objects.get_or_create(
                name=role_name
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Created role: {role_name}"
                    )
                )
            else:
                self.stdout.write(
                    f"Updating role: {role_name}"
                )

            # Rebuild this group's permissions
            group.permissions.clear()

            for model in role_info["models"]:

                content_type = ContentType.objects.get_for_model(
                    model
                )

                for permission_type in role_info["permissions"]:

                    codename = (
                        f"{permission_type}_"
                        f"{model._meta.model_name}"
                    )

                    try:

                        permission = Permission.objects.get(
                            content_type=content_type,
                            codename=codename,
                        )

                        group.permissions.add(permission)

                        self.stdout.write(
                            self.style.SUCCESS(
                                f"  + {content_type.app_label}."
                                f"{codename}"
                            )
                        )

                    except Permission.DoesNotExist:

                        self.stdout.write(
                            self.style.ERROR(
                                f"  Permission not found: "
                                f"{content_type.app_label}."
                                f"{codename}"
                            )
                        )

        self.stdout.write(
            self.style.SUCCESS(
                "\nRoles and permissions configured successfully."
            )
        )

