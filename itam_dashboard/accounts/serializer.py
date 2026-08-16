from django.contrib.auth.models import User
from django.contrib.auth.models import Group
from rest_framework import serializers

class UserSerializer(serializers.ModelSerializer):

    roles = serializers.SerializerMethodField()
    permissions = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'roles','permissions']

    def get_roles(self, obj):
        group=obj.groups.first()
        return [group.name] if group else []  

    def get_permissions(self, obj):
        return list(obj.get_all_permissions())


     

class UserCreateSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True
    )

    role = serializers.CharField(
        write_only=True
    )

    class Meta:

        model = User

        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "password",
            "role",
        ]

    def create(self, validated_data):

        role_name = validated_data.pop(
            "role"
        )

        password = validated_data.pop(
            "password"
        )

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        from django.contrib.auth.models import Group

        group, created = Group.objects.get_or_create(
            name=role_name
        )

        user.groups.add(group)

        return user    





class GroupSerializer(serializers.ModelSerializer):

    permissions = serializers.SerializerMethodField()

    class Meta:

        model = Group

        fields = [
            "id",
            "name",
            "permissions"
        ]

    def get_permissions(self, obj):

        return [
            permission.codename
            for permission in obj.permissions.all()
        ]    






