from django.apps import AppConfig


class NotesConfig(AppConfig):
    name = 'notes'

    # ==========================================
    # FLAW: Security Logging and Monitoring Failures
    # ==========================================
    # VULNERABLE CODE:
    # ready() is not implemented, so notes/signals.py is never loaded
    # and failed login attempts are never logged.

    # ==========================================
    # FIX: Security Logging and Monitoring Failures
    # ==========================================
    # def ready(self):
    #     import notes.signals