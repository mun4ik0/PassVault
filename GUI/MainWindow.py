from PySide6.QtWidgets import (
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QHBoxLayout,
    QVBoxLayout,
    QWidget,
)
from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon
import qtawesome as qta

from GUI.DatabaseMenu import DatabaseMenu
from GUI.LogMenu import LogMenu
from vault import Vault

icon_color : str = "#e0e0e0"
icon_size : int = 35

class MainWindow(QMainWindow):
    def __init__(self, vault: Vault):
        super().__init__()
        self.setWindowTitle("MainWindow")
        self.resize(550, 600)
        self.vault = vault
        self.stacks : dict[str, QWidget] = {}

        self.nav_icons: dict[str, QIcon] = {
            "DatabaseMenu": qta.icon(
                "fa6s.database",
                color=icon_color
            ),
            "LogMenu": qta.icon(
                "fa6s.address-book",
                color=icon_color
            )
        }

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        top_layout = QHBoxLayout()
        top_layout.setObjectName("TopLayout")
        self.stack = QStackedWidget()

        for classname in [DatabaseMenu, LogMenu]:
            self.stacks[classname.__name__] = classname(self.vault)
            self.stack.addWidget(self.stacks[classname.__name__])

        for name, widget in self.stacks.items():
            new_btn = QPushButton()
            new_btn.setIcon(self.nav_icons[name])
            new_btn.setIconSize(QSize(icon_size, icon_size))
            new_btn.clicked.connect(
                lambda checked=False, w=widget: self.set_menu(w)
            )
            new_btn.setObjectName("NavBtn")
            top_layout.addWidget(new_btn)

        top_layout.addStretch()
        self.stack.setCurrentIndex(0)

        main_layout.addLayout(top_layout)
        main_layout.addWidget(self.stack)

    def set_menu(self, widget : QWidget) -> None:
        self.stack.setCurrentWidget(widget)
