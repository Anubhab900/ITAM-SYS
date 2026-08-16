from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AssetArchieveViewSet, AssetViewSet, CategoryArchieveViewSet,AssignmentArchieveViewSet, CategoryViewSet , AssignmentViewSet, MaintenanceViewSet, LocationViewSet, AssetUnitViewSet, DepartmentViewSet

from accounts.views import (UserManagementViewSet,RoleViewSet)
from .views import RegisterView

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = DefaultRouter()
router.register(r'assets', AssetViewSet)
router.register(r'asset-archives', AssetArchieveViewSet)
router.register(r'category-archives', CategoryArchieveViewSet)
router.register(r'assignment-archives', AssignmentArchieveViewSet)

router.register(r'users', UserManagementViewSet, basename="users")
router.register(r'roles', RoleViewSet, basename="roles" )

router.register(r'categories', CategoryViewSet)
router.register(r'assignments', AssignmentViewSet)
router.register(r'maintenance', MaintenanceViewSet)
router.register(r'locations', LocationViewSet)
router.register(r'asset-units', AssetUnitViewSet)
router.register(r'departments', DepartmentViewSet)

  

urlpatterns = [
    path( "auth/", include("accounts.urls")),
    
    path(
        "auth/register/",
        RegisterView.as_view(),
        name="register",
    ),

    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path(
        "Notifications/",
        include("notifications.urls")
    ),
    
    path('', include(router.urls)),
    
    
  
    

]
