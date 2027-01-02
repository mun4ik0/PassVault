from PySide6.QtWidgets import QLabel
from PySide6.QtGui import QMouseEvent
from PySide6.QtCore import Signal, Qt

class ClickableLabel(QLabel):
    clicked = Signal()
    def __init__(self, text : str):
        super().__init__(text)
        self.setObjectName("ClickableLabel")
    def mousePressEvent(self, event : QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.clicked.emit()
        super().mousePressEvent(event)