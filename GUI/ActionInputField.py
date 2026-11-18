from PySide6.QtWidgets import (
    QApplication,
    QLineEdit,
    QPushButton,
    QHBoxLayout,
    QFrame
)
from PySide6.QtCore import Qt, QSize, QTimer
from PySide6.QtGui import QIcon
import qtawesome as qta

icon_color: str = "#e0e0e0"
icon_size: int = 20


class ActionInputField(QFrame):
    def __init__(
        self,
        placeholder_text: str | None = None,
        content: str | None = None,
        is_password: bool = False,
        is_for_show: bool = False,
    ):
        super().__init__()
        self.setObjectName("ActionInputField")
        self.setFixedHeight(42)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 6, 0)
        layout.setSpacing(4)

        self.icons: dict[str, QIcon] = {
            "eye-open": qta.icon("ei.eye-open", color=icon_color),
            "eye-close": qta.icon("ei.eye-close", color=icon_color),
            "copy": qta.icon("fa6.copy", color=icon_color),
            "check": qta.icon("fa5s.check", color=icon_color)
        }

        self.line_edit = QLineEdit() if content is None else QLineEdit(str(content))
        self.line_edit.setFrame(False)
        self.line_edit.setFixedWidth(180)
        layout.addWidget(self.line_edit)

        if is_for_show:
            self.line_edit.setReadOnly(True)
            self.line_edit.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        else:
            self.line_edit.setPlaceholderText(placeholder_text or "")

        if is_password:
            self.line_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.eye_btn = self._create_icon_button("EntryModeBtn", self.icons["eye-close"])
            self.eye_btn.clicked.connect(self.change_visibility_mode)
            layout.addWidget(self.eye_btn)

        if is_for_show:
            self.copy_btn = self._create_icon_button("CopyBtn", self.icons["copy"])
            self.copy_btn.clicked.connect(self.copy_to_clipboard)
            layout.addWidget(self.copy_btn)

    def _create_icon_button(self,object_name : str, icon: QIcon) -> QPushButton:
        btn = QPushButton()
        btn.setObjectName(object_name)
        btn.setIcon(icon)
        btn.setIconSize(QSize(icon_size, icon_size))
        btn.setFixedSize(icon_size + 10, icon_size + 10)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        return btn

    def change_visibility_mode(self) -> None:
        if self.line_edit.echoMode() == QLineEdit.EchoMode.Password:
            self.line_edit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.eye_btn.setIcon(self.icons["eye-open"])
        else:
            self.line_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.eye_btn.setIcon(self.icons["eye-close"])

    def copy_to_clipboard(self) -> None:
        QApplication.clipboard().setText(self.line_edit.text())
        self.copy_btn.setIcon(self.icons["check"])
        QTimer.singleShot(1500, lambda: self.copy_btn.setIcon(self.icons["copy"]))

    def text(self) -> str:
        return self.line_edit.text()

    def setText(self, text: str) -> None:
        self.line_edit.setText(text)

    def clear_text(self):
        self.line_edit.clear()