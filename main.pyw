import sys          #argv for Qt and exit codes
from pathlib import Path          #Object-style file paths
from vault import Vault          #Core class: register, login, keys
from GUI.LoginDialog import LoginDialog          #Login window
from GUI.MainWindow import MainWindow          #Main window
from GUI.HandCursorFilter import cursor_filter
from PySide6.QtWidgets import (
    QApplication,          #App object and event loop
    QDialog,          #Base class for dialogs
    QMessageBox,          #Standard message boxes
)
from utils.qss_loader import load_qss          #Loads a QSS stylesheet
from utils.localization import loc
from encrypt import hash_name          #Deterministic hex name for folders
from exceptions import (
    UserNotFoundError,          #No such user
    WrongPasswordError,          #Wrong password
    TooManyAttemptsError,          #Attempt limit reached
    NonExistentEntry,
    FailedDeletePrivateData,
    AlreadyInDb,
    UserExistsError,
    TooShortInput,
    FailedWriteBytes
)
LOCALES_PATH : Path = Path(__file__).parent / "system_strings.json"
STYLESHEET_PATH : Path = Path(__file__).parent / "GUI" / "styles" / "style.qss"
VAULTS_DIR : Path = Path(__file__).parent / "vaults"
__vaults : dict[str, Vault] = {}
vault : Vault | None = None

def __get_vault(login: str) -> Vault:
    if len(login) < 8:
        raise TooShortInput
    key = hash_name(login)
    if key not in __vaults: 
        __vaults[key] = Vault(VAULTS_DIR / key)
    return __vaults[key]

def login_with_data(
        dialog: LoginDialog,
        login : str,
        password : str
        ) -> None:
    if len(password) < 8:
        raise TooShortInput
    global vault
    login = login.strip().casefold()
    candidate = __get_vault(login)
    if dialog.is_user_logining:
        if candidate.logger is None:
            candidate.load_logger()

        try:
            candidate.login(password)
        except UserNotFoundError:
            QMessageBox.warning(
                dialog,
                loc.common("error"),
                loc.common("user_is_not_found")
            )
            return
        except WrongPasswordError:
            QMessageBox.critical(dialog,
                                 loc.common("error"),
                                 dialog.strings["incorrect_input_text"]
                                 )
            return
        except TooManyAttemptsError:
            QMessageBox.critical(dialog,
                                 loc.common("error"),
                                 dialog.strings["too_many_incorrect_attempts_text"]
                                 )
            return
        except FailedDeletePrivateData as e:
            QMessageBox.critical(
                dialog,
                loc.common("error"),
                e
            )
            return
    else:
        try:
            candidate.register(password)
        except UserExistsError:
            QMessageBox.warning(
                dialog,
                loc.common("warning"),
                dialog.strings["user_is_already_exists"]
            )
            return
        except FailedWriteBytes as e:
            QMessageBox.critical(
                dialog,
                loc.common("error"),
                f"{loc.common("failed_write_bytes")}, {e}"
            )
            return

    vault = candidate
    dialog.accept()


def __recording(
        title : str,
        username : str,
        password : str
        ) -> None:
    try:
        vault.db.add_data(title, username, password)
    except AlreadyInDb:
        pass
    vault.save_database()

def __delete_data(
        title : str,
        username : str
        ) -> None:
    try:
        vault.db.delete_data(title, username)
        vault.save_database()
    except NonExistentEntry:
        pass

def main() -> None:
    if not loc.load_locale(LOCALES_PATH):
        sys.exit(-1)
    loc.get_locale()

    app = QApplication(sys.argv)
    app.installEventFilter(cursor_filter)


    try:
        app.setStyleSheet(load_qss(STYLESHEET_PATH))
    except OSError:
        sys.exit(-1)

    loginDialog = LoginDialog()
    loginDialog.registration_requested.connect(lambda l, p: login_with_data(loginDialog, l, p))

    if loginDialog.exec() != QDialog.DialogCode.Accepted or vault is None:
        sys.exit(-1)

    try:
        vault.get_database()
        vault.get_logs()

    except OSError:
        QMessageBox.critical(
            app,
            loc.common("error"),
            loc.common("db_load_error")
        )


    gui = MainWindow(vault)


    gui.add_data_requested.connect(lambda t, u, p: __recording(t, u, p))
    gui.delete_data_requested.connect(lambda t, u: __delete_data(t, u))
    gui.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
