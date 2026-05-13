from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton, QTabWidget
from app.desktop.gadget.pending_gadget import PendingGadget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AxisFlow - AXIS 3D")
        self.resize(1280, 820)
        tabs = QTabWidget()
        tabs.addTab(self._simple_view("Dashboard local"), "Dashboard")
        tabs.addTab(self._simple_view("Clientes"), "Clientes")
        tabs.addTab(self._simple_view("Conceptos"), "Conceptos")
        tabs.addTab(self._simple_view("Máquinas"), "Máquinas")
        tabs.addTab(self._simple_view("Cotizaciones"), "Cotizaciones")
        tabs.addTab(self._simple_view("Pedidos"), "Pedidos")
        tabs.addTab(self._simple_view("Mantenimiento"), "Mantenimiento")
        w = QWidget(); l = QVBoxLayout(w); l.addWidget(tabs)
        btn = QPushButton("Abrir gadget")
        btn.clicked.connect(self.open_gadget)
        l.addWidget(btn)
        self.setCentralWidget(w)
        self.gadget = None

    def _simple_view(self, title: str) -> QWidget:
        w = QWidget(); l = QVBoxLayout(w); l.addWidget(QLabel(title)); return w

    def open_gadget(self):
        if self.gadget is None:
            self.gadget = PendingGadget()
        self.gadget.show()
