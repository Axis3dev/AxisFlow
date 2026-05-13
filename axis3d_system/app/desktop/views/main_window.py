from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QListWidget, QStackedWidget, QLabel, QVBoxLayout, QPushButton
from app.desktop.gadget.gadget_window import GadgetWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('AXIS 3D System')
        root=QWidget(); self.setCentralWidget(root)
        lay=QHBoxLayout(root)
        self.nav=QListWidget(); self.nav.addItems(['Dashboard','Clientes','Cotizaciones','Pedidos','Máquinas','Mantenimientos','Configuración'])
        lay.addWidget(self.nav,1)
        self.stack=QStackedWidget(); lay.addWidget(self.stack,5)
        self.stack.addWidget(self._panel('Dashboard Operativo', with_gadget=True))
        for t in ['Clientes','Cotizaciones','Pedidos','Máquinas','Mantenimientos','Configuración']:
            self.stack.addWidget(self._panel(t))
        self.nav.currentRowChanged.connect(self.stack.setCurrentIndex)

    def _panel(self, title:str, with_gadget:bool=False):
        w=QWidget(); l=QVBoxLayout(w); l.addWidget(QLabel(f'<h2>{title}</h2>'))
        if with_gadget:
            b=QPushButton('Abrir Gadget'); b.clicked.connect(self.open_gadget); l.addWidget(b)
        l.addStretch(); return w

    def open_gadget(self):
        self.g = GadgetWindow(); self.g.show()
