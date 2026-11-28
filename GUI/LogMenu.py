from PySide6.QtWidgets import (
    QLabel,
    QWidget,
    QScrollArea,
    QFrame,
    QVBoxLayout
)
from PySide6.QtCore import Qt
from vault import Vault

class LogMenu(QWidget):
    def __init__(self,vault: Vault):
        super().__init__()
        self.vault = vault

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)

        self.log_label = QLabel()
        self.log_label.setObjectName("LogWidget")
        self.log_label.setWordWrap(True)
        self.log_label.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.log_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        self.scroll_area.setWidget(self.log_label)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.scroll_area)

        self.update_logs()

    def update_logs(self) -> None:
        logs = self.vault.logger.logs if self.vault.logger else []
        self.log_label.setText("\n".join(str(line) for line in logs))
