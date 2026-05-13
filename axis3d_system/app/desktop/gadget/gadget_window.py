from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget

class GadgetWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('AXIS Gadget')
        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)
        self.resize(320, 460)
        l=QVBoxLayout(self)
        l.addWidget(QLabel('<b>Pendientes críticos</b>'))
        self.list=QListWidget(); l.addWidget(self.list)
        self.timer=QTimer(self); self.timer.timeout.connect(self.refresh); self.timer.start(30000)
        self.refresh()
    def refresh(self):
        self.list.clear(); self.list.addItems(['Cotizaciones pendientes: 0','Vencidas hoy: 0','Mantenimientos urgentes: 0'])
