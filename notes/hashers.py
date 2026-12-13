import hashlib
from django.contrib.auth.hashers import BasePasswordHasher


# ==========================================
# FLAW: Cryptographic Failures
# ==========================================

class WeakMD5Hasher(BasePasswordHasher):
    # VULNERABLE CODE:
    # Passwords are hashed with plain, unsalted MD5.
    algorithm = "weak_md5"

    def salt(self):
        return ""

    def encode(self, password, salt):
        return "%s$%s" % (self.algorithm, hashlib.md5(password.encode()).hexdigest())

    def verify(self, password, encoded):
        return encoded == self.encode(password, "")

    def safe_summary(self, encoded):
        algorithm, hash_value = encoded.split("$", 1)
        return {"algorithm": algorithm, "hash": hash_value}


# ==========================================
# FIX: Cryptographic Failures
# ==========================================
# FIX: Remove WeakMD5Hasher from PASSWORD_HASHERS in settings.py
# and let Django use its default PBKDF2PasswordHasher instead.