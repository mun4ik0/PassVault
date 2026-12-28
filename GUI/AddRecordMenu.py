from PySide6.QtWidgets import (
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QWidget,
    QFrame,
    QMessageBox
)
from GUI.ActionInputField import ActionInputField
from PySide6.QtCore import Signal, Qt
from utils.localization import loc


class InputField(QHBoxLayout):
    def __init__(self, placeholder_text: str):
        super().__init__()
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText(str(placeholder_text))
        self.addWidget(self.input_field)


class AddRecordMenu(QWidget):
    add_data_requested = Signal(str, str, str)
    to_call_generate_menu = Signal()

    def __init__(self):
        super().__init__()
        root_layout = QVBoxLayout(self)
        root_layout.addStretch()
        root_frame = QFrame()
        root_frame.setFixedWidth(300)
        root_frame_layout = QVBoxLayout(root_frame)
        self.strings = loc.getitem("AddRecordMenu")

        self.titleField = ActionInputField(placeholder_text=self.strings["add_title_placeholder_text"])
        self.usernameField = ActionInputField(placeholder_text=self.strings["add_username_placeholder_text"])
        self.passwordField = ActionInputField(
            placeholder_text = self.strings["add_password_placeholder_text"],
            is_password=True
        )
        self.call_generate_btn = QPushButton(loc.common("generate"))
        self.call_generate_btn.clicked.connect(self.to_call_generate_menu.emit)

        self.submit_button = QPushButton(self.strings["submit_btn_text"])
        self.submit_button.clicked.connect(self.__call_recording)

        root_frame_layout.addWidget(self.titleField)
        root_frame_layout.addSpacing(15)
        root_frame_layout.addWidget(self.usernameField)
        root_frame_layout.addSpacing(15)
        root_frame_layout.addWidget(self.passwordField)
        root_frame_layout.addSpacing(15)
        root_frame_layout.addWidget(self.call_generate_btn)
        root_frame_layout.addSpacing(15)
        root_frame_layout.addWidget(self.submit_button)

        root_layout.addWidget(root_frame, alignment=Qt.AlignmentFlag.AlignCenter)
        root_layout.addStretch()

    def __call_recording(self) -> None:
        title = self.titleField.text()
        username = self.usernameField.text()
        password = self.passwordField.text().strip()

        if not title.strip() or not password.strip() or not username.strip():
            QMessageBox.warning(
                self,
                loc.common("warning"),
                loc.common("incomplete_input")
            )
            return

        self.add_data_requested.emit(title, username, password)
        self.titleField.clear_text()
        self.usernameField.clear_text()
        self.passwordField.clear_text()
