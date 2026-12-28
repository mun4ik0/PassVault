from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QFrame,
    QPushButton,
    QSlider,
    QCheckBox,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox
)
from PySide6.QtCore import Qt, Signal
from utils.localization import loc
from utils.generate import generate
from GUI.ActionInputField import ActionInputField


class GenerateMenu(QWidget):
    use_generated_password = Signal(str)

    def __init__(self):
        super().__init__()
        self.strings = loc.getitem("GenerateMenu")
        self.checkBoxes: list[QCheckBox] = []

        main_layout = QVBoxLayout(self)
        root_frame = QFrame()
        root_frame.setFixedWidth(500)

        root_layout = QVBoxLayout(root_frame)
        slider_layout = QHBoxLayout()
        checkBoxes_layout = QVBoxLayout()
        bottom_layout = QHBoxLayout()

        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(8, 64)
        self.slider.setValue(24)
        self.slider.setSingleStep(1)
        self.slider.setObjectName("GenerateLenSlider")

        self.slider_label = QLabel(f"{self.strings['length']}: {self.slider.value()}")
        self.slider_label.ensurePolished()
        max_text = f"{self.strings['length']}: {self.slider.maximum()}"
        self.slider_label.setFixedWidth(self.slider_label.fontMetrics().horizontalAdvance(max_text) + 8)

        self.slider.valueChanged.connect(
            lambda val: self.slider_label.setText(f"{self.strings['length']}: {val}")
        )

        slider_layout.addWidget(self.slider_label)
        slider_layout.addSpacing(15)
        slider_layout.addWidget(self.slider)

        root_layout.addLayout(slider_layout)
        root_layout.addSpacing(15)

        parameters: tuple[str, ...] = (
            self.strings["uppercase"],
            self.strings["lowercase"],
            self.strings["integers"],
            self.strings["special_symbols"]
        )

        for parameter in parameters:
            checkBox = QCheckBox(str(parameter))
            checkBox.setObjectName("GenerateParam")
            checkBox.setChecked(True)
            self.checkBoxes.append(checkBox)
            checkBoxes_layout.addWidget(checkBox)

        root_layout.addLayout(checkBoxes_layout)
        root_layout.addSpacing(15)

        self.generated_passwordField = ActionInputField(
            is_password=True,
            is_for_show=True
        )
        root_layout.addWidget(self.generated_passwordField)
        root_layout.addSpacing(15)

        self.cancel_btn = QPushButton(loc.common("cancel"))

        use_btn = QPushButton(self.strings["use"])
        use_btn.clicked.connect(self.__call_use)

        generate_btn = QPushButton(loc.common("generate"))
        generate_btn.clicked.connect(self.__call_generate)

        bottom_layout.addWidget(self.cancel_btn, alignment=Qt.AlignmentFlag.AlignLeft)
        bottom_layout.addWidget(use_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        bottom_layout.addWidget(generate_btn, alignment=Qt.AlignmentFlag.AlignRight)

        root_layout.addLayout(bottom_layout)
        main_layout.addWidget(root_frame, alignment=Qt.AlignmentFlag.AlignCenter)

    def __call_use(self) -> None:
        text = self.generated_passwordField.text()
        if not text:
            QMessageBox.warning(
                self,
                loc.common("warning"),
                self.strings["empty_generated_field"]
            )
            return
        self.use_generated_password.emit(text)

    def __call_generate(self) -> None:
        flags: list[bool] = [cb.isChecked() for cb in self.checkBoxes]
        if not any(flags):
            QMessageBox.warning(
                self,
                loc.common("warning"),
                self.strings["no_generation_parameters_selected"]
            )
            return
        generated_string = generate(self.slider.value(), *flags)
        self.generated_passwordField.setText(generated_string)
