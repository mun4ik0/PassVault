from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, HashingError
from argon2.low_level import hash_secret_raw, Type
import base64
from cryptography.fernet import Fernet, InvalidToken
from exceptions import WrongPasswordError,  InvalidKeyError, EmptyInput
_hasher = PasswordHasher()
class Encryptor:
    def __init__(self, key : bytes):
        try:
            self._fernet = Fernet(key)
        except InvalidKeyError:
            raise InvalidKeyError("Invalid key")
        self.salt = None


    def encrypt(self, string : str) -> bytes:
        return self._fernet.encrypt(string.encode('utf-8'))



    def decrypt(self, string : bytes) -> str:
        try:
            return self._fernet.decrypt(string).decode('utf-8')
        except (InvalidToken, UnicodeDecodeError):
            raise WrongPasswordError("Invalid password")



def derive_key(password : str,salt : bytes) -> bytes:
    if password and len(salt) == 16:
        try:
            raw = hash_secret_raw(
                secret = password.encode('utf-8'),
                    salt = salt,
                    time_cost=3,
                    memory_cost=64*1024,
                    parallelism=4,
                    hash_len=32,
                    type=Type.ID
                )
            return base64.urlsafe_b64encode(raw)
        except HashingError:
            raise InvalidKeyError("Invalid hash")
    else:
        raise InvalidKeyError("Invalid key")


__APP_SALT : bytes = b"PassVaultV1-salt"

def hash_name(value: str) -> str:
    if not value:
        raise EmptyInput("The input is empty")
    try:
        raw = hash_secret_raw(
            secret=value.encode("utf-8"),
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