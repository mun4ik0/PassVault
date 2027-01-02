from PySide6.QtWidgets import (
                               QPushButton,
                               QVBoxLayout,
                               QDialog,
                               QMessageBox,
                               QFrame,
                               QLabel
)
from PySide6.QtCore import Signal, Qt
from GUI.ActionInputField import ActionInputField
from GUI.ClickableLabel import ClickableLabel
from utils.localization import loc

class LoginDialog(QDialog):
    registration_requested = Signal(str,str)
    def __init__(self):
        super().__init__()
        self.strings: dict[str, str] = loc.getitem("LoginDialog")
        self.setWindowTitle(self.strings["login"])
        self.setObjectName("LoginDialog")
        self.resize(300,250)
        self.setWindowFlags(
            self.windowFlags()
            | Qt.WindowType.Window
            | Qt.WindowType.WindowMinimizeButtonHint
            | Qt.WindowType.WindowMaximizeButtonHint
            | Qt.WindowType.WindowCloseButtonHint
        )
        self.is_user_logining = True
        main_layout = QVBoxLayout(self)
        main_layout.addStretch()

        login_frame = QFrame()
        login_frame.setFixedWidth(380)
        login_layout = QVBoxLayout(login_frame)
        self.loginField = ActionInputField(
            placeholder_text = self.strings["entry_login_placeholder_text"]
        )
        

        self.passwordField = ActionInputField(
            placeholder_text = self.strings["entry_password_placeholder_text"],
            is_password = True
        )




        self.sendButton = QPushButton(self.strings["login"])
        self.sendButton.setObjectName("SendButton")
        self.sendButton.clicked.connect(self.submit)




        login_layout.addWidget(self.loginField)
        login_layout.addWidget(self.passwordField)


        login_layout.addWidget(self.sendButton)

        main_layout.addWidget(login_frame, alignment = Qt.AlignmentFlag.AlignCenter)
        main_layout.addStretch()

        self.link = ClickableLabel(self.strings["registration"])
        self.link.clicked.connect(self.change_state)

        main_layout.addWidget(self.link, alignment = Qt.AlignmentFlag.AlignCenter)

    def submit(self) -> None:
        password = str(self.passwordField.text()).strip()
        login = str(self.loginField.text()).strip().casefold()

        if not password or not login:
            QMessageBox.warning(
                self,
                loc.common("error"),
                loc.common("incomplete_input")
            )
            return
        elif len(password) < 8 or len(login) < 8:
            QMessageBox.warning(
                self,
                loc.common("error"),
                self.strings["minimal_len_error_text"]
            )
            return
        self.registration_requested.emit(login, password)
        self.passwordField.clear_text()
        self.loginField.clear_text()

    def change_state(self) -> None:
        self.is_user_logining = not self.is_user_logining

        if self.is_user_logining:
            self.setWindowTitle(self.strings["login"])
            self.sendButton.setText(self.strings["login"])
            self.link.setText(self.strings["registration"])
        else:
            self.setWindowTitle(self.strings["registration"])
            self.sendButton.setText(self.strings["registration"])
            self.link.setText(self.strings["login"])