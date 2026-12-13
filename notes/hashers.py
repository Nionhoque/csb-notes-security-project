import hashlib
from django.contrib.auth.hashers import BasePasswordHasher


class WeakMD5Hasher(BasePasswordHasher):
    # vulnerability: salasanat hashataan suolaamattomalla md5:llä, helppo murtaa rainbow table -hyökkäyksellä
    # fix: poista tämä hasher PASSWORD_HASHERS-listasta, käytä vain PBKDF2PasswordHasher:ia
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