import logging
from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver

logger = logging.getLogger("django.security")


@receiver(user_login_failed)
def log_failed_login(sender, credentials, **kwargs):
    logger.warning("Failed login attempt for username: %s", credentials.get("username"))