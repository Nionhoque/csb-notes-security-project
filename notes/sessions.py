from django.contrib.sessions.backends.db import SessionStore as DBStore


class SessionStore(DBStore):
    session_counter = 0

    # vulnerability: session id is just a counter, easy to guess (broken authentication)
    # fix: return super()._get_new_session_key() to use django's random session ids
    def _get_new_session_key(self):
        SessionStore.session_counter += 1
        return "session-" + str(SessionStore.session_counter)