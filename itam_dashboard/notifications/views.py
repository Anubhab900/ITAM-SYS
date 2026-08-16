from django.shortcuts import render

# Create your views here.


from rest_framework import generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .models import Notification
from .serializers import NotificationSerializer
from .services import create_notification


class NotificationListView(generics.ListAPIView):

    serializer_class = NotificationSerializer

    permission_classes = [
        permissions.IsAuthenticated
    ]

    def get_queryset(self):
        return Notification.objects.filter(
            user=self.request.user
        ).order_by("-created_at")


@api_view(["PATCH"])
@permission_classes([permissions.IsAuthenticated])
def mark_notification_read(request, pk):

    try:
        notification = Notification.objects.get(
            pk=pk,
            user=request.user
        )

        notification.is_read = True
        notification.save()

        return Response({
            "message": "Notification marked as read"
        })

    except Notification.DoesNotExist:

        return Response(
            {"error": "Notification not found"},
            status=404
        )


@api_view(["PATCH"])
@permission_classes([permissions.IsAuthenticated])
def mark_all_notifications_read(request):

    Notification.objects.filter(
        user=request.user,
        is_read=False
    ).update(is_read=True)

    return Response({
        "message": "All notifications marked as read"
    })


@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def send_email(request):

    recipient = request.data.get("recipient")
    subject = request.data.get("subject")
    message = request.data.get("message")

    if not recipient:
        return Response(
            {"error": "Recipient is required."},
            status=400
        )

    if not subject:
        return Response(
            {"error": "Subject is required."},
            status=400
        )

    if not message:
        return Response(
            {"error": "Message is required."},
            status=400
        )

    # Find recipient user
    from django.contrib.auth import get_user_model

    User = get_user_model()

    try:
        user = User.objects.get(
            email=recipient
        )

    except User.DoesNotExist:

        return Response(
            {
                "error": (
                    "No ITAM user exists with "
                    "this email address."
                )
            },
            status=404
        )

    # Create notification + send email
    create_notification(
        user=user,
        title=subject,
        message=message,
        notification_type="system",
        send_email=True,
    )

    return Response({
        "message": "Email sent successfully."
    })