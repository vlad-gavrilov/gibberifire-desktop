"""Protect screen view implementation."""

from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtCore import Qt
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import QApplication, QFrame, QHBoxLayout, QScrollArea, QVBoxLayout, QWidget

from .widgets import build_log_panel, build_text_panel

if TYPE_CHECKING:
    from gibberifire_desktop.presenters.base import ScreenPresenter

if TYPE_CHECKING:
    from PySide6.QtWidgets import QWidget as QtWidget


class ProtectView(QWidget):
    """Protect screen UI."""

    def __init__(self, pipeline_panel: QtWidget) -> None:
        """Initialize the protect view."""
        super().__init__()
        self._presenter: ScreenPresenter | None = None
        self._pipeline_panel = pipeline_panel

        self._panel = build_text_panel('Protect')
        self._log_panel = build_log_panel()

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(16, 16, 16, 16)
        content_layout.setSpacing(12)

        top_row = QHBoxLayout()
        top_row.addWidget(self._pipeline_panel, 1)
        top_row.addWidget(self._panel.container, 3)

        content_layout.addLayout(top_row)
        content_layout.addWidget(self._log_panel.container)
        scroll.setWidget(content)
        root.addWidget(scroll)

        self._panel.run_button.clicked.connect(self._on_run)
        self._panel.clear_button.clicked.connect(self._on_clear)
        self._panel.copy_button.clicked.connect(self._on_copy)
        self._bind_shortcuts()

    def set_presenter(self, presenter: ScreenPresenter) -> None:
        """Attach presenter after construction."""
        self._presenter = presenter

    def get_input_text(self) -> str:
        """Return input text."""
        return self._panel.input_text.toPlainText()

    def set_output_text(self, value: str) -> None:
        """Set output text."""
        self._panel.output_text.setPlainText(value)

    def set_status_message(self, message: str) -> None:
        """Set status message."""
        self._set_status(message, 'info')

    def show_error(self, message: str) -> None:
        """Show an error message."""
        self._set_status(message, 'error')

    def update_log(self, log_text: str) -> None:
        """Update log output."""
        self._log_panel.log_text.setPlainText(log_text)

    def _on_run(self) -> None:
        """Handle run click."""
        if self._presenter is None:
            return
        self._presenter.on_run()

    def _on_clear(self) -> None:
        """Handle clear click."""
        if self._presenter is None:
            return
        self._presenter.on_clear()

    def _on_copy(self) -> None:
        """Handle copy click."""
        if self._presenter is None:
            return
        text = self._panel.output_text.toPlainText()
        if not text:
            self._set_status('Nothing to copy.', 'neutral')
            return
        clipboard = QApplication.clipboard()
        if clipboard is None:
            self._set_status('Clipboard unavailable.', 'error')
            return
        clipboard.setText(text)
        self._presenter.on_copy()

    def _bind_shortcuts(self) -> None:
        """Bind keyboard shortcuts for the view."""
        self._run_shortcut = QShortcut(QKeySequence('Meta+Return'), self)
        self._run_shortcut.setContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
        self._run_shortcut.activated.connect(self._on_run)

        self._copy_shortcut = QShortcut(QKeySequence('Meta+Shift+C'), self)
        self._copy_shortcut.setContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
        self._copy_shortcut.activated.connect(self._on_copy)

        self._clear_shortcut = QShortcut(QKeySequence('Meta+L'), self)
        self._clear_shortcut.setContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
        self._clear_shortcut.activated.connect(self._on_clear)

    def _set_status(self, message: str, status: str) -> None:
        """Update status label text and style."""
        self._panel.status_label.setText(message)
        self._panel.status_label.setProperty('status', status)
        self._panel.status_label.style().unpolish(self._panel.status_label)
        self._panel.status_label.style().polish(self._panel.status_label)

    def trigger_run(self) -> None:
        """Invoke the run action."""
        self._on_run()

    def trigger_copy(self) -> None:
        """Invoke the copy action."""
        self._on_copy()

    def trigger_clear(self) -> None:
        """Invoke the clear action."""
        self._on_clear()
