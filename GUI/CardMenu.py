from PySide6.QtWidgets import (
    QLabel,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
    QFrame,
    QPushButton
)
from PySide6.QtCore import Qt, Signal

from GUI.ActionInputField import ActionInputField
from utils.localization import loc


class Card(QFrame):
    def __init__(self, content_title: str, content: str, password_card: bool = False):
        super().__init__()
        self.setObjectName("CardRow")

        content_layout = QHBoxLayout(self)
        content_layout.setContentsMargins(16, 8, 16, 8)
        content_layout.setSpacing(12)

        label = QLabel(str(content_title))
        content_layout.addWidget(label, alignment = Qt.AlignmentFlag.AlignLeft)
        content_layout.addStretch()

        field = ActionInputField(
            content=content,
            is_password=password_card,
            is_for_show=True,
        )
        field.setMinimumWidth(210)
        content_layout.addWidget(field)


class CardMenu(QWidget):
    to_call_deleting = Signal(str, str)
    def __init__(self, content_title: str, username: str, password: str):
        super().__init__()

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(16, 16, 16, 16)
        main_layout.addStretch()

        card_container = QFrame()
        card_container.setObjectName("CardWidget")
        card_container.setMaximumWidth(560)

        layout = QVBoxLayout(card_container)
        layout.setContentsMargins(20, 20, 20, 24)
        layout.setSpacing(16)

        title = QLabel(str(content_title))
        title.setObjectName("CardTitle")
        layout.addWidget(title)

        username_card = Card(loc.common("username"), username)
        password_card = Card(loc.common("password"), password, password_card=True)

        self.delete_btn = QPushButton(loc.common("delete"))
        self.delete_btn.setObjectName("DangerButton")
        self.delete_btn.clicked.connect(lambda: self.to_call_deleting.emit(str(content_title),str(username)))


        layout.addWidget(username_card)
        layout.addWidget(password_card)
        layout.addWidget(self.delete_btn, alignment = Qt.AlignmentFlag.AlignRight)
        main_layout.addWidget(card_container, alignment = Qt.AlignmentFlag.AlignCenter)
        main_layout.addStretch()


