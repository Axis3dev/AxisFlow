from PySide6.QtCore import Qt
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel

class PendingGadget(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AxisFlow Gadget")
        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)
        self.resize(320, 220)
        lay = QVBoxLayout(self)
        lay.addWidget(QLabel("Pendientes"))
        lay.addWidget(QLabel("- Cotizaciones pendientes"))
        lay.addWidget(QLabel("- Pedidos en cola"))
        lay.addWidget(QLabel("- Mantenimientos urgentes"))
