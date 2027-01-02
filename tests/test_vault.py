from contextlib import nullcontext
import pytest
from vault import Vault
from encrypt import hash_name
from pathlib import Path
from exceptions import (
    TooShortInput,
    UserExistsError,
    WrongPasswordError,
    TooManyAttemptsError,
    UserNotFoundError,
)


@pytest.fixture(scope="module")
def vault(tmp_path_factory):
    path = tmp_path_factory.mktemp("shared_session")
    vault = Vault(path)
    return vault


@pytest.mark.parametrize("password, expectation", [
    ("password", nullcontext()),
    ("pass123", pytest.raises(TooShortInput)),
    ("password", pytest.raises(UserExistsError)),
])
def test_register(vault, password, expectation):
    with expectation:
        vault.register(password)


@pytest.mark.parametrize("password, expectation", [
    ("password", nullcontext()),
    ("pass123", pytest.raises(TooShortInput)),
    ("wrong1_password", pytest.raises(WrongPasswordError)),
    ("wrong2_password", pytest.raises(WrongPasswordError)),
    ("wrong3_password", pytest.raises(WrongPasswordError)),
    ("wrong4_password", pytest.raises(WrongPasswordError)),
    ("wrong5_password", pytest.raises(TooManyAttemptsError)),
])
def test_login(vault, password, expectation):
    with expectation:
        vault.login(password)
