"""Application entry point for the Gibberifire desktop UI."""

from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication

from gibberifire_desktop.views.main_window import MainWindow
from gibberifire_desktop.views.styles import APP_QSS


def main() -> int:
    """Run the desktop application."""
    app = QApplication(sys.argv)
    app.setApplicationName('Gibberifire')
    app.setApplicationDisplayName('Gibberifire')
    app.setOrganizationName('Gibberifire')
    app.setStyleSheet(APP_QSS)
    window = MainWindow()
    window.resize(900, 600)
    window.show()
    return app.exec()
