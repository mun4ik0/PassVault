import shutil
from pathlib import Path
import os
from exceptions import (
                        FailedWriteBytes,
                        NonExistentDirError,
                        FailedReplaceFileError,
                        FailedCopyFileError
)
from encrypt import hash_name
class Storage:
    def __init__(self, working_dir_path: Path):
        self.working_dir_path = working_dir_path
        folder = working_dir_path.name

        def p(label: str) -> Path:
            return working_dir_path / (hash_name(f"{folder}:{label}") + ".bin")

        self.file_database_path = p("database")
        self.file_database_temp_path = p("database_temp")
        self.file_database_backup_path = p("database_backup")
        self.file_log_path = p("log")
        self.file_log_temp_path = p("log_temp")
        self.file_log_backup_path = p("log_backup")
        self.file_credentials_path = p("credentials")
        self.file_credentials_temp_path = p("credentials_temp")
        self.file_credentials_backup_path = p("credentials_backup")

    def make_working_dir(self) -> None:
        try:
            self.working_dir_path.mkdir(parents=True, exist_ok=True)
        except OSError:
            raise OSError("Failed to make user`s dir")

    def remove_all(self) -> bool:
        if self.working_dir_path.is_dir():
            try:
                shutil.rmtree(self.working_dir_path)
                return True
            except OSError:
                return False
        else:
            return False

    def load_database(self):
        if self.file_database_path.is_file():
            try:
                with open(self.file_database_path,"rb") as f:
                    data = f.read()
                    return data
            except OSError:
                if self.file_database_backup_path.is_file():
                    try:
                        with open(self.file_database_backup_path, "rb") as f:
                            data = f.read()
                            return data
                    except OSError:
                        pass
                raise OSError("Failed to load database")

        else:
            return None

    def load_logs(self) -> list[bytes]:
        if self.file_log_path.is_file():
            try:
                with open(self.file_log_path,"rb") as log_file:
                    return [line.strip() for line in log_file if line.strip()]
            except OSError as e:
                raise OSError from e
        else:
            return []

    def delete_database(self) -> bool:
        if self.file_database_path.is_file() or self.file_database_backup_path.is_file():
            try:
                self.file_database_path.unlink(missing_ok = True)
                self.file_database_backup_path.unlink(missing_ok=True)
                return True
            except OSError:
                raise OSError("Failed to remove database file")
        return False
            

    def delete_logs(self) -> None:
        if self.file_log_path.is_file() or self.file_log_backup_path.is_file():
            try:
                self.file_log_path.unlink(missing_ok=True)
                self.file_log_backup_path.unlink(missing_ok=True)
            except OSError:
                raise OSError("Failed to remove log file or backup log file")


    def save_database(self, data) -> None:
        if self.file_database_path.is_file():
            try:
                shutil.copy(self.file_database_path,self.file_database_backup_path)
            except OSError:
                raise FailedCopyFileError("Failed to copy file")
        if isinstance(data,bytes): pass
        else : raise BytesWarning("Invalid data")
        try:
            with open(self.file_database_temp_path,"wb") as f:
                f.write(data)
                f.flush()
                os.fsync(f.fileno())
        except OSError:
            raise OSError("Failed to write data to file")
        try:
            os.replace(self.file_database_temp_path, self.file_database_path)
        except OSError:
            raise FailedReplaceFileError("Failed to replace file")


    def write_bytes(self,path : Path,data : bytes) -> None:
        if path.parent.is_dir():
            try:
                with open(path,"wb") as f:
                    f.write(data)
            except OSError:
                raise FailedWriteBytes("Failed to write to file")
        else:
            raise NonExistentDirError("Invalid path")


    def delete_private_data(self) -> None:
        try:
            self.file_database_path.unlink(missing_ok=True)
            self.file_database_backup_path.unlink(missing_ok=True)
        except OSError as e:
           raise OSError from e

