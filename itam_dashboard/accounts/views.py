from django.shortcuts import render

from accounts.serializer import UserSerializer
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, login, logout 

from django.contrib.auth.models import User

from .serializer import UserSerializer,GroupSerializer
from .permissions import IsAdmin

from .serializer import UserCreateSerializer
from django.contrib.auth.models import Group


# Create your views here.
class LoginView(APIView):
    permission_classes=[
        AllowAny
    ]

    def post(self,request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        ) 

        if user is None:

            return Response(
                {
                    "detail": "Invalid username or password."
                },
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not user.is_active:

            return Response(
                {
                    "detail": "User account is disabled."
                },
                status=status.HTTP_403_FORBIDDEN
            )

        refresh = RefreshToken.for_user(user)

        return Response({

            "access": str(
                refresh.access_token
            ),

            "refresh": str(
                refresh
            ),

            "user": UserSerializer(user).data

        })

class CurrentUserView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        serializer = UserSerializer(
            request.user
        )

        return Response(
            serializer.data
        )   


class UserViewSet(ModelViewSet):
    queryset = User.objects.all()

    serializer_class= UserSerializer

    permission_classes=[IsAdmin]

class UserManagementViewSet(ModelViewSet):

    queryset = User.objects.all()

    permission_classes = [
        IsAdmin
    ]

    def get_serializer_class(self):

        if self.action == "create":
            return UserCreateSerializer

        return UserSerializer   

    def destroy(self, request, *args, **kwargs):

       user = self.get_object()

       if user == request.user:

         return Response(
            {
                "detail":
                "You cannot delete your own account."
            },
            status=400
        )

       return super().destroy(
        request,
        *args,
        **kwargs
    )

class RoleViewSet(ModelViewSet):

    queryset = Group.objects.all()

    serializer_class = GroupSerializer

    permission_classes = [
        IsAdmin
    ]