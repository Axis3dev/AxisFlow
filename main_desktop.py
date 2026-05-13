import sys
from pathlib import Path
from PySide6.QtWidgets import QApplication
from app.desktop.views.main_window import MainWindow
from app.core.paths import ensure_dirs


def main() -> None:
    ensure_dirs()
    app = QApplication(sys.argv)
    theme = Path("app/desktop/themes/light_theme.qss")
    if theme.exists():
        app.setStyleSheet(theme.read_text(encoding="utf-8"))
    win = MainWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
