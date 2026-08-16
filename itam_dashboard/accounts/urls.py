from django.urls import path

from .views import LoginView, CurrentUserView
from rest_framework_simplejwt.views import (TokenRefreshView,)

urlpatterns = [

    path(
        "login/",
        LoginView.as_view()
    ),

    path(
        "refresh/",
        TokenRefreshView.as_view()
    ),

    path(
        "me/",
        CurrentUserView.as_view()
    ),

]



