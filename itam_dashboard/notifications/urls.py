from django.urls import path
from .views import send_email

from .views import (
    NotificationListView,
    mark_notification_read,
    mark_all_notifications_read,
)


urlpatterns = [
    path(
        "",
        NotificationListView.as_view(),
        name="Notifications"
    ),

    path(
        "<int:pk>/read/",
        mark_notification_read,
        name="mark-notification-read"
    ),

    path(
        "read-all/",
        mark_all_notifications_read,
        name="mark-all-notifications-read"
    ),
    path(
        "send/",
        send_email,
        name="send-email"
    ),
]