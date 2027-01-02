from PySide6.QtCore import QObject, QEvent, Qt
from PySide6.QtWidgets import QPushButton
from GUI.ClickableLabel import ClickableLabel

class HandCursorFilter(QObject):
    def eventFilter(self, obj : QObject, event : QEvent):
        if event.type() == QEvent.Type.Enter and isinstance(obj, (QPushButton, ClickableLabel)):
            obj.setCursor(Qt.CursorShape.PointingHandCursor)
        return super().eventFilter(obj, event)

cursor_filter = HandCursorFilter()