from logger import EventLogger
from database import Database
from encrypt import Encryptor
from storage import Storage
from pathlib import Path
import json
import os
import logging
from exceptions import (FailedWriteBytes,
                        UserExistsError,
                        UserNotFoundError,
                        WrongPasswordError,
                        TooManyAttemptsError,
                        FailedDeletePrivateData,
                        TooShortInput
                        )

_SALT_SIZE : int = 16
_CHECK_PHRASE : str = "PassVault-check-v1"         #len = 18


class Vault:
    def __init__(
            self,
            working_dir_path : Path
            ):
        self._ATTEMPTS : int = 0
        self.working_dir_path : Path = working_dir_path
        self.working_dir_name : str = working_dir_path.stem
        self.storage : Storage = Storage(working_dir_path)
        self.db : Database = Database()
        self.logger : EventLogger | None = None
        self.encryptor : Encryptor | None = None


    def register(
            self,
            password : str
            ) -> None:
        if len(password) < 8:
            raise TooShortInput
        if self.storage.file_credentials_path.is_file():
            raise UserExistsError("User already exists")
        self.storage.make_working_dir()
        self.load_logger()

        salt = os.urandom(_SALT_SIZE)
        encryptor = Encryptor(password, salt)
        token = encryptor.encrypt(_CHECK_PHRASE)

        try:
            self.storage.write_bytes(self.storage.file_credentials_path, salt + token)
        except FailedWriteBytes as e:
            raise FailedWriteBytes("Failed to write credentials") from e

        encryptor.salt = salt
        self.encryptor = encryptor
        self.load_logger()
        self.logger.log(self.encryptor.encrypt("Successfully log up").decode("utf-8"))

    def login(
            self,
            password : str
            ) -> None:
        if len(password) < 8:
            raise TooShortInput
        path = self.storage.file_credentials_path
        if not path.is_file():
            raise UserNotFoundError("User not found")
        try:
            data = path.read_bytes()
        except OSError as e:
            raise OSError("Failed to read credentials file") from e

        salt = data[:_SALT_SIZE]
        token = data[_SALT_SIZE:]
        __encryptor = Encryptor(password, salt)
        if self.logger is None:
            self.load_logger()
        try:
            ok = __encryptor.decrypt(token) == _CHECK_PHRASE
        except WrongPasswordError:
            ok = False
        if not ok:
            self._ATTEMPTS += 1
            if self._ATTEMPTS >= 5:
                try:
                    self.storage.delete_private_data()
                except OSError as e:
                    self.logger.log(__encryptor.encrypt(f"Failed to remove private data:\t{e}").decode("utf-8"))
                    raise FailedDeletePrivateData("Failed to remove private data")
                self.logger.log(__encryptor.encrypt("For security reasons, the database has been removed").decode("utf-8"))
                raise TooManyAttemptsError("Too many attempts")
            raise WrongPasswordError("Wrong password")

        self._ATTEMPTS = 0
        __encryptor.salt = salt
        self.encryptor = __encryptor
        self.load_logger()
        self.logger.log(self.encryptor.encrypt("Successfully log in").decode("utf-8"))

    def load_logger(self) -> None:
        if self.logger is None:
            self.logger = EventLogger(self.storage.file_log_path)
            logging.basicConfig(
                level = logging.INFO,
                format="%(asctime)s %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )

    def get_database(self) -> None:
        blob = self.storage.load_database()
        if not blob:
            self.db.data = {}
            return
        try:
            self.db.data = json.loads(self.encryptor.decrypt(blob))
        except (WrongPasswordError, json.JSONDecodeError) as e:

            raise OSError("Database is corrupted") from e

    def get_logs(self) -> None:
        encrypted_logs : list[bytes] = self.storage.load_logs()
        self.logger.logs = [self.encryptor.decrypt(line) for line in encrypted_logs[-100:]]


    def save_database(self) -> None:
        blob = self.encryptor.encrypt(json.dumps(self.db.data, ensure_ascii=False))
        self.storage.save_database(blob)
