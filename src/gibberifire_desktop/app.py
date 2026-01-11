"""Application entry point for the Gibberifire desktop UI."""

from __future__ import annotations

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow


def create_main_window() -> QMainWindow:
    """Create the main application window."""
    window = QMainWindow()
    window.setWindowTitle('Gibberifire')

    label = QLabel('Gibberifire Desktop UI (placeholder)')
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    window.setCentralWidget(label)

    return window


def main() -> int:
    """Run the desktop application."""
    app = QApplication(sys.argv)
    app.setApplicationName('Gibberifire')
    app.setApplicationDisplayName('Gibberifire')
    app.setOrganizationName('Gibberifire')
    window = create_main_window()
    window.resize(900, 600)
    window.show()
    return app.exec()
