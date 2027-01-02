import builtins
import pytest
from storage import Storage
from exceptions import (
    FailedWriteBytes,
    NonExistentDirError,
    FailedReplaceFileError,
    FailedCopyFileError,
)


def test_storage_init_paths(tmp_path):
    work_dir = tmp_path / "test_user_vault"
    st = Storage(work_dir)

    paths = [
        st.file_database_path,
        st.file_database_temp_path,
        st.file_database_backup_path,
        st.file_log_path,
        st.file_log_temp_path,
        st.file_log_backup_path,
        st.file_credentials_path,
        st.file_credentials_temp_path,
        st.file_credentials_backup_path,
    ]

    assert st.working_dir_path == work_dir
    assert len(set(paths)) == 9
    for p in paths:
        assert p.parent == work_dir
        assert p.suffix == ".bin"


def test_make_working_dir_and_remove_all(tmp_path):
    work_dir = tmp_path / "nested" / "user_vault"
    st = Storage(work_dir)

    assert not work_dir.exists()
    st.make_working_dir()
    assert work_dir.is_dir()

    st.make_working_dir()

    assert st.remove_all() is True
    assert not work_dir.exists()

    assert st.remove_all() is False


@pytest.fixture
def storage(tmp_path):
    st = Storage(tmp_path / "user_vault")
    st.make_working_dir()
    return st


def test_load_database_when_empty(storage):
    assert storage.load_database() is None


def test_save_and_load_database_with_backup(storage):
    first_data = b"encrypted_v1"
    second_data = b"encrypted_v2"

    storage.save_database(first_data)
    assert storage.file_database_path.is_file()
    assert not storage.file_database_temp_path.exists()
    assert not storage.file_database_backup_path.exists()
    assert storage.load_database() == first_data

    storage.save_database(second_data)
    assert storage.file_database_backup_path.is_file()
    assert storage.file_database_backup_path.read_bytes() == first_data
    assert storage.load_database() == second_data


def test_save_database_invalid_type(storage):
    with pytest.raises(BytesWarning):
        storage.save_database("not_bytes_string")


def test_load_database_fallback_to_backup(storage, monkeypatch):
    storage.save_database(b"backup_version")
    storage.save_database(b"corrupted_main_version")

    real_open = builtins.open

    def fake_open(file, *args, **kwargs):
        if file == storage.file_database_path:
            raise OSError("Simulated read error on main db")
        return real_open(file, *args, **kwargs)

    monkeypatch.setattr(builtins, "open", fake_open)

    assert storage.load_database() == b"backup_version"


def test_load_database_both_files_fail(storage, monkeypatch):
    storage.save_database(b"v1")
    storage.save_database(b"v2")

    def always_fail_open(*args, **kwargs):
        raise OSError("Disk failure")

    monkeypatch.setattr(builtins, "open", always_fail_open)

    with pytest.raises(OSError, match="Failed to load database"):
        storage.load_database()


def test_delete_database(storage):
    assert storage.delete_database() is False

    storage.save_database(b"v1")
    storage.save_database(b"v2")

    assert storage.delete_database() is True
    assert not storage.file_database_path.exists()
    assert not storage.file_database_backup_path.exists()


def test_delete_private_data(storage):
    storage.save_database(b"v1")
    storage.save_database(b"v2")

    storage.delete_private_data()
    assert not storage.file_database_path.exists()
    assert not storage.file_database_backup_path.exists()


def test_load_and_delete_logs(storage):
    assert storage.load_logs() == []

    raw_logs = b"  line_1  \n\nline_2\r\n   \n  line_3\n"
    storage.file_log_path.write_bytes(raw_logs)
    storage.file_log_backup_path.write_bytes(b"old_log")

    assert storage.load_logs() == [b"line_1", b"line_2", b"line_3"]

    storage.delete_logs()
    assert not storage.file_log_path.exists()
    assert not storage.file_log_backup_path.exists()


def test_write_bytes_success(storage):
    target = storage.file_credentials_path
    payload = b"salt_and_verifier"

    storage.write_bytes(target, payload)
    assert target.read_bytes() == payload


def test_write_bytes_non_existent_dir(tmp_path):
    st = Storage(tmp_path / "missing_folder")
    with pytest.raises(NonExistentDirError):
        st.write_bytes(st.file_credentials_path, b"data")


def test_save_database_copy_error(storage, monkeypatch):
    storage.save_database(b"initial")

    def fail_copy(*args, **kwargs):
        raise OSError("Copy failed")

    monkeypatch.setattr("storage.shutil.copy", fail_copy)

    with pytest.raises(FailedCopyFileError):
        storage.save_database(b"new_data")


def test_save_database_replace_error(storage, monkeypatch):
    def fail_replace(*args, **kwargs):
        raise OSError("Replace failed")

    monkeypatch.setattr("storage.os.replace", fail_replace)

    with pytest.raises(FailedReplaceFileError):
        storage.save_database(b"new_data")
