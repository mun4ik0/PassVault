from PySide6.QtWidgets import (
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QHBoxLayout,
    QVBoxLayout,
    QWidget
)
from PySide6.QtCore import Signal, QSize
from PySide6.QtGui import QIcon
import qtawesome as qta

from GUI.DatabaseMenu import DatabaseMenu
from GUI.LogMenu import LogMenu
from GUI.AddRecordMenu import AddRecordMenu
from GUI.CardMenu import CardMenu
from GUI.GenerateMenu import GenerateMenu
from vault import Vault

icon_color : str = "#e0e0e0"
icon_size : int = 35


class MainWindow(QMainWindow):
    add_data_requested = Signal(str, str, str)
    delete_data_requested = Signal(str, str)

    def __init__(self, vault: Vault):
        super().__init__()
        self.setWindowTitle("PassVault")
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

        self.stacks["DatabaseMenu"].card_selected.connect(self.show_card_details)
        self.stacks["DatabaseMenu"].to_call_recording_menu.connect(self.show_add_record_menu)
        self.stack.setCurrentIndex(0)

        main_layout.addLayout(top_layout)
        main_layout.addWidget(self.stack)

    def _clear_dynamic_widgets(self) -> None:
        for i in reversed(range(self.stack.count())):
            w = self.stack.widget(i)
            if isinstance(w, (CardMenu, AddRecordMenu, GenerateMenu)):
                self.stack.removeWidget(w)
                w.deleteLater()

    def set_menu(self, widget : QWidget) -> None:
        self._clear_dynamic_widgets()
        self.stack.setCurrentWidget(widget)

    def show_card_details(
        self,
        title : str,
        username : str,
        password : str
    ) -> None:
        self._clear_dynamic_widgets()
        card_details = CardMenu(title, username, password)
        card_details.to_call_deleting.connect(self._on_delete)
        self.stack.addWidget(card_details)
        self.stack.setCurrentWidget(card_details)

    def show_add_record_menu(self) -> None:
        self._clear_dynamic_widgets()
        add_record_menu = AddRecordMenu()
        add_record_menu.add_data_requested.connect(self._on_record_added)
        add_record_menu.to_call_generate_menu.connect(
            lambda: self.show_generate_menu(add_record_menu)
        )
        self.stack.addWidget(add_record_menu)
        self.stack.setCurrentWidget(add_record_menu)

    def show_generate_menu(self, add_record_menu: AddRecordMenu) -> None:
        generate_menu = GenerateMenu()
        generate_menu.use_generated_password.connect(
            lambda pwd: self._close_generate_menu(add_record_menu, generate_menu, pwd)
        )
        generate_menu.cancel_btn.clicked.connect(
            lambda: self._close_generate_menu(add_record_menu, generate_menu)
        )
        self.stack.addWidget(generate_menu)
        self.stack.setCurrentWidget(generate_menu)

    def _close_generate_menu(
        self,
        add_record_menu : AddRecordMenu,
        generate_menu : GenerateMenu,
        password : str | None = None
    ) -> None:
        if password is not None:
            add_record_menu.passwordField.setText(password)
        self.stack.removeWidget(generate_menu)
        generate_menu.deleteLater()
        self.stack.setCurrentWidget(add_record_menu)

    def _on_record_added(
        self,
        title : str,
        username : str,
        password : str
    ) -> None:
        self.add_data_requested.emit(title, username, password)
        self.stacks["DatabaseMenu"].update_content()
        self.set_menu(self.stacks["DatabaseMenu"])

    def _on_delete(
        self,
        title : str,
        username : str
    ) -> None:
        self.delete_data_requested.emit(title, username)
        self.stacks["DatabaseMenu"].update_content()
        self.set_menu(self.stacks["DatabaseMenu"])
