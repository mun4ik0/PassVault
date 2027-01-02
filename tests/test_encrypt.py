from encrypt import Encryptor, hash_name
from exceptions import (
                        WrongPasswordError,
                        InvalidKeyError,
                        EmptyInput,
                        TooShortInput,
                        InvalidSalt
                        )
from cryptography.fernet import InvalidToken
import pytest
from contextlib import nullcontext
import os

@pytest.mark.parametrize("input, salt, expectation", [
    ("password", os.urandom(16), nullcontext()),
    ("", os.urandom(16), pytest.raises(EmptyInput)),
    ("password", b"", pytest.raises(EmptyInput)),
    ("short", os.urandom(16), pytest.raises(TooShortInput)),
    ("password", os.urandom(17), pytest.raises(InvalidSalt))

])
def test_init(input,salt, expectation):
    with expectation:
        encryptor = Encryptor(input, salt)


@pytest.fixture(scope="module")
def encryptor():
    salt = os.urandom(16)
    return Encryptor("password", salt)


@pytest.mark.parametrize("text", [
    "simple_password",
    "Кириллица123!@#",
    "",
    "a" * 1000,
])

def test_encrypt_and_decrypt(encryptor, text):
    encrypted = encryptor.encrypt(text)

    assert isinstance(encrypted, bytes)
    assert encrypted != text.encode("utf-8")
    assert encryptor.decrypt(encrypted) == text


def test_encrypt_is_non_deterministic(encryptor):
    text = "same_secret"
    assert encryptor.encrypt(text) != encryptor.encrypt(text)

@pytest.mark.parametrize("input, expectation",[
    ("login123", nullcontext()),
    ("", pytest.raises(EmptyInput)),
    ("short", pytest.raises(TooShortInput))
])
def test_hash_name(input, expectation):
    with expectation:
        hash_name(input)