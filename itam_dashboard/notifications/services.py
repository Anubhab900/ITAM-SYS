from django.core.mail import send_mail
from django.conf import settings

from .models import Notification


def create_notification(
    user,
    title,
    message,
    notification_type="system",
    send_email=True,
):
    """
    Creates an in-app notification and optionally
    sends an email to the specified user.
    """

    # Create in-app notification
    notification = Notification.objects.create(
        user=user,
        title=title,
        message=message,
        notification_type=notification_type,
    )

    # Send email if enabled and user has an email address
    if send_email and user and user.email:

        try:
            send_mail(
                subject=title,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )

            notification.email_sent = True
            notification.save(
                update_fields=["email_sent"]
            )

            print(
                f"Email sent successfully to {user.email}"
            )

        except Exception as e:

            print(
                f"Failed to send email to "
                f"{user.email}: {e}"
            )

    return notification