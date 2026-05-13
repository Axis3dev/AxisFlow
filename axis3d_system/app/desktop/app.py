from PySide6.QtWidgets import QApplication
from app.desktop.views.main_window import MainWindow
from app.core.theme_manager import APP_QSS
import sys

def run_desktop():
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_QSS)
    w = MainWindow(); w.showMaximized()
    sys.exit(app.exec())
