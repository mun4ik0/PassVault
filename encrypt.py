from argon2 import PasswordHasher
from argon2.exceptions import HashingError
from argon2.low_level import hash_secret_raw, Type
import base64
from cryptography.fernet import Fernet, InvalidToken
from exceptions import (
                        WrongPasswordError,
                        InvalidKeyError,
                        EmptyInput,
                        TooShortInput,
                        InvalidSalt
                        )

__APP_SALT : bytes = b"PassVaultV1-salt"
_hasher = PasswordHasher()

class Encryptor:
    def __init__(self, password: str, salt: bytes):
        key = self._derive_key(password, salt)
        try:
            self._fernet = Fernet(key)
        except ValueError:
            raise InvalidKeyError("Invalid key")

    @staticmethod
    def _derive_key(password: str, salt: bytes) -> bytes:
        if not password or not salt:
            raise EmptyInput
        elif len(password) < 8:
            raise TooShortInput
        if len(salt) != 16:
            raise InvalidSalt

        try:
            raw = hash_secret_raw(
                secret=password.encode('utf-8'),
                salt=salt,
                time_cost=3,
                memory_cost=64 * 1024,
                parallelism=4,
                hash_len=32,
                type=Type.ID
            )
            return base64.urlsafe_b64encode(raw)
        except HashingError:
            raise InvalidKeyError("Invalid hash")



    def encrypt(self, string : str) -> bytes:
        return self._fernet.encrypt(string.encode('utf-8'))



    def decrypt(self, string : bytes) -> str:
        try:
            return self._fernet.decrypt(string).decode('utf-8')
        except (InvalidToken, UnicodeDecodeError):
            raise WrongPasswordError("Invalid password")


def hash_name(input : str) -> str:
    if not input:
        raise EmptyInput
    elif len(input) < 8:
        raise TooShortInput
    try:
        raw = hash_secret_raw(
            secret=input.encode("utf-8"),
            salt=__APP_SALT,
            time_cost=2,
            memory_cost=19 * 1024,
            parallelism=1,
            hash_len=16,
            type=Type.ID,
        )
    except HashingError:
        raise InvalidKeyError("Invalid hash")
    return raw.hex()