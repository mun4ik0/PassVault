from PySide6.QtWidgets import (QLabel,
                               QPushButton,
                               QHBoxLayout,
                               QVBoxLayout,
                               QWidget,
                               QFrame,
                               QScrollArea
                               )
from PySide6.QtCore import Signal, Qt, QSize
from PySide6.QtGui import QMouseEvent, QIcon
from vault import Vault
import qtawesome as qta


icon_size : int = 20


class Tile(QFrame):
    link = Signal()
    clicked = Signal()
    def __init__(self, title: str, username: str, password: str):
        super().__init__()
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setObjectName("Tile")
        self.clicked.connect(self.link.emit)
        layout = QHBoxLayout(self)

        title_label = QLabel(title)
        layout.addWidget(title_label)


    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
                self.clicked.emit()
        super().mousePressEvent(event)


class DatabaseMenu(QWidget):
    card_selected = Signal(str,str,str)
    to_call_recording_menu = Signal()
    def __init__(self, vault : Vault):
        super().__init__()
        icons : dict[str, QIcon] = {
            "add_button_icon" : qta.icon(
                "ri.add-box-line",
                color="#FFFFFF"
            )
        }
        self.vault = vault
        self.setObjectName("DBMenu")
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)

        top_layout = QHBoxLayout()
        root_layout.addLayout(top_layout)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.Shape.NoFrame)
        root_layout.addWidget(scroll_area)

        scroll_content = QWidget()
        content_layout = QVBoxLayout(scroll_content)
        content_layout.setContentsMargins(0, 0, 0, 0)

        self.cards_layout = QVBoxLayout()
        self.cards_layout.setContentsMargins(0, 0, 0, 0)

        content_layout.addLayout(self.cards_layout)
        content_layout.addStretch()

        scroll_area.setWidget(scroll_content)

        self.update_content()

        self.add_btn = QPushButton()
        self.add_btn.setObjectName("AddBtn")
        self.add_btn.clicked.connect(self.to_call_recording_menu.emit)
        self.add_btn.setIcon(icons["add_button_icon"])
        self.add_btn.setIconSize(QSize(icon_size, icon_size))



        root_layout.addWidget(self.add_btn, alignment = Qt.AlignmentFlag.AlignCenter)

    def update_content(self) -> None:
        while self.cards_layout.count():
            item = self.cards_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        if self.vault.db.database:
            for title, data in self.vault.db.database.items():
                for username, password in data.items():
                    card = Tile(title, username, password)
                    card.link.connect(lambda t=title, u=username, p=password: self.card_selected.emit(t,u,p))
                    self.cards_layout.setContentsMargins(0, 0, 0, 0)
                    self.cards_layout.addWidget(card)


