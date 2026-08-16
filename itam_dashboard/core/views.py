from urllib import request
from accounts.permissions import ModelPermission
from rest_framework.permissions import IsAuthenticated,AllowAny
from django.http import JsonResponse
from django.shortcuts import render
from rest_framework import viewsets
from .models import ArchieveAssignment, Asset,ArchieveAsset, Asset_Unit, Department, Location, User, Category, Assignment, Maintenance, ArchieveCategory
from .serializers import ArchieveAssetSerializer, AssetSerializer, AssetUnitSerializer, DepartmentSerializer, LocationSerializer,  UserSerializer,RegisterSerializer, CategorySerializer,CategoryArchieveSerializer , AssignmentSerializer, MaintenanceSerializer
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework.views import APIView
from rest_framework import status

from notifications.services import create_notification

# Create your views here.

class AssetViewSet(viewsets.ModelViewSet):
    queryset = Asset.objects.all()
    serializer_class = AssetSerializer
    permission_classes = [IsAuthenticated]

   
        
    def update(self, request, *args, **kwargs):
        
        asset= self.get_object()
        assigned_user = request.data.get("assigned_to")

        
        asset.save()

        # Send notification here
        create_notification(
            user=asset.assigned_to,
            title="Asset Assigned To You",
            message=(
                f"An asset has been assigned to you.\n\n"
                f"Asset: {asset.asset_name}\n"
                f"Asset ID: {asset.asset_id}\n"
                f"Please check the ITAM system for more details."
            ),
            notification_type="asset_assigned",
        )

        create_notification(
                 user=previous_user,
                 title="Asset Returned",
                message=(
            f"The following asset has been returned:\n\n"
            f"Asset: {asset.asset_name}\n"
            f"Asset ID: {asset.asset_id}"
            ),
            notification_type="asset_returned",
          )

        return Response(
            AssetSerializer(asset).data
        )

    
    def get_queryset(self):
        user = self.request.user

        if user.groups.filter(name="Admin").exists():
            return Asset.objects.all()

        if user.groups.filter(name="Manager").exists():
            return Asset.objects.all()

        return Asset.objects.filter(
            assigned_to=user,
            
        ).distinct()

    

    
    
class AssetArchieveViewSet(viewsets.ModelViewSet):
    queryset = ArchieveAsset.objects.all()
    serializer_class = ArchieveAssetSerializer

    permission_classes = [
            IsAuthenticated
        ]

    
    

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

   
    
    permission_classes = [
            IsAuthenticated
        ]

    

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    permission_classes = [
            IsAuthenticated
        ]

    def create(self, request, *args, **kwargs):   # ✅ override default
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)      

class CategoryArchieveViewSet(viewsets.ModelViewSet):
    queryset = ArchieveCategory.objects.all()
    serializer_class = CategoryArchieveSerializer   

    permission_classes = [
            IsAuthenticated
        ]


class AssignmentViewSet(viewsets.ModelViewSet):
    queryset = Assignment.objects.all()
    serializer_class = AssignmentSerializer

    permission_classes = [
            IsAuthenticated
        ]

class AssignmentArchieveViewSet(viewsets.ModelViewSet):
    queryset = ArchieveAssignment.objects.all()
    serializer_class = AssignmentSerializer

    permission_classes = [
            IsAuthenticated
        ]

    

class MaintenanceViewSet(viewsets.ModelViewSet):
    queryset = Maintenance.objects.all()
    serializer_class = MaintenanceSerializer

    
    
    
    permission_classes = [
            IsAuthenticated
        ]

    def perform_create(self, serializer):

     maintenance = serializer.save()

     create_notification(
        user=self.request.user,
        title="Maintenance Scheduled",
        message=(
            f"Maintenance has been scheduled for an asset.\n\n"
            f"Asset: {maintenance.assetId}\n"
            f"Maintenance ID: {maintenance.maintenance_id}\n"
            f"Maintenance Date: {maintenance.maintenance_date}\n"
            f"Maintenance Type: {maintenance.maintenance_type}\n"
            f"Cost: {maintenance.maintenance_cost}\n"
            f"Performed By: {maintenance.maintenance_performed_by}"
        ),
        notification_type="maintenance",
    )

    def create(self, request, *args, **kwargs):   # ✅ correct
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def partial_update(self, request, *args, **kwargs):  # ✅ instead of update_maintenance
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

class LocationViewSet(viewsets.ModelViewSet):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer

    permission_classes = [
            IsAuthenticated
        ]

class AssetUnitViewSet(viewsets.ModelViewSet):
    queryset = Asset_Unit.objects.all()
    serializer_class = AssetUnitSerializer

    permission_classes = [
            IsAuthenticated
        ]

class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def create(self, request, *args, **kwargs):   # ✅ override default
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data) 






class RegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(
            data=request.data
        )

        if serializer.is_valid():

            user = serializer.save()

            return Response(
                {
                    "message": "User registered successfully.",
                    "user": {
                        "id": user.pk,
                        "username": user.username,
                        "email": user.email,
                    },
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

