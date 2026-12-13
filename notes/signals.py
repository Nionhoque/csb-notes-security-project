# VULNERABLE CODE:
# This receiver exists but is never loaded (see notes/apps.py), so
# failed login attempts are never logged anywhere.

import logging
from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver

logger = logging.getLogger("django.security")


@receiver(user_login_failed)
def log_failed_login(sender, credentials, **kwargs):
    logger.warning("Failed login attempt for username: %s", credentials.get("username"))