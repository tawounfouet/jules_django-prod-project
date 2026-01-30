from celery import shared_task
from django.contrib.auth import get_user_model

@shared_task
def send_welcome_email(user_id):
    User = get_user_model()
    try:
        user = User.objects.get(pk=user_id)
        # Simulate sending email
        print(f"Sending welcome email to {user.email}")
        return f"Email sent to {user.email}"
    except User.DoesNotExist:
        return "User not found"
