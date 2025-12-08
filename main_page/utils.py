import random
import string
from django.core.mail import send_mail
from django.conf import settings
from datetime import datetime

def send_custom_email(subject, message, recipient_list):
    """
    Sends an email using Django's send_mail function.
    """
    if not isinstance(recipient_list, list):
        recipient_list = [recipient_list]
        
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            recipient_list,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

def get_client_ip(request):
    """
    Retrieves the client IP address from the request.
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def generate_random_string(length=10):
    """
    Generates a random string of fixed length.
    """
    letters = string.ascii_letters + string.digits
    return ''.join(random.choice(letters) for i in range(length))

def format_datetime(dt_obj):
    """
    Formats a datetime object to a readable string.
    """
    if not dt_obj:
        return ""
    return dt_obj.strftime("%Y-%m-%d %H:%M:%S")
