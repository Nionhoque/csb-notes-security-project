from django.contrib.sessions.backends.db import SessionStore as DBStore


# ==========================================
# FLAW: Identification and Authentication Failures
# ==========================================

class SessionStore(DBStore):
    session_counter = 0

    def _get_new_session_key(self):
        # VULNERABLE CODE:
        # Session IDs are predictable, sequential integers instead of random values.
        SessionStore.session_counter += 1
        return "session-" + str(SessionStore.session_counter)


# ==========================================
# FIX: Identification and Authentication Failures
# ==========================================

# class SessionStore(DBStore):
#     def _get_new_session_key(self):
#         # FIX: Use Django's own random, cryptographically secure session key.
#         return super()._get_new_session_key()