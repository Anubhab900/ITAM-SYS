from rest_framework import serializers
from .models import ArchieveAsset, ArchieveCategory, Asset, Asset_Unit, Department, User , Category , Assignment , Maintenance , Location
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User, Group

class AssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset
        fields = '__all__'

class ArchieveAssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchieveAsset
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class CategoryArchieveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchieveCategory
        fields = '__all__'        

class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assignment
        fields = '__all__'

class MaintenanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Maintenance
        fields = '__all__'

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = '__all__'

class AssetUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset_Unit
        fields = ['asset_unit_id', 'asset_type', 'serial_number', 'asset_warranty_expiry_date', 'asset_ptr']  # Include the asset_ptr field

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'                        



User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    role = serializers.ChoiceField(
        choices=[
            ("User", "User"),
            ("Manager", "Manager"),
            ("Admin", "Admin"),
        ],
        write_only=True
    )


    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "password",
            "role",
            
        ]

    def validate_username(self, value):
        if User.objects.filter(
            username=value
        ).exists():
            raise serializers.ValidationError(
                "Username already exists."
            )

        return value

    def validate_email(self, value):
        if value and User.objects.filter(
            email=value
        ).exists():
            raise serializers.ValidationError(
                "Email already exists."
            )

        return value

    def create(self, validated_data):
        role=validated_data.pop("role")

        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data.get("email", ""),
            password=validated_data["password"],
           
        )

        group, created = Group.objects.get_or_create(
            name=role
        )

        user.groups.add(group)
        return user




        