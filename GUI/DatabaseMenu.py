from PySide6.QtWidgets import (
    QPushButton,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
    QFrame,
    QScrollArea
)
from PySide6.QtCore import Signal, Qt, QSize
from PySide6.QtGui import QIcon
from vault import Vault
import qtawesome as qta

icon_size : int = 20

class DatabaseMenu(QWidget):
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

        self.add_btn = QPushButton()
        self.add_btn.setObjectName("AddBtn")
        self.add_btn.clicked.connect(self.to_call_recording_menu.emit)
        self.add_btn.setIcon(icons["add_button_icon"])
        self.add_btn.setIconSize(QSize(icon_size, icon_size))

        root_layout.addWidget(self.add_btn, alignment = Qt.AlignmentFlag.AlignCenter)
