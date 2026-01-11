"""Presenter for protect screen operations."""

from __future__ import annotations

from time import perf_counter
from typing import TYPE_CHECKING

from gibberifire_desktop.models.gibberifire_service import GibberifireService
from gibberifire_desktop.models.profile_builder import build_profile

if TYPE_CHECKING:
    from gibberifire_desktop.models.log_store import LogStore

from .base import ScreenContext, ScreenPresenter, TextView


class ProtectPresenter(ScreenPresenter):
    """Handle protect operations for a single screen."""

    def __init__(self, view: TextView, context: ScreenContext, log_store: LogStore) -> None:
        """Initialize the presenter."""
        self._view = view
        self._context = context
        self._log = log_store
        self._service = GibberifireService()

    def on_run(self) -> None:
        """Run protection and update the view."""
        input_text = self._view.get_input_text()
        if not input_text:
            self._view.show_error('Please enter text to protect.')
            return

        start = perf_counter()
        try:
            profile = build_profile(self._context.profile)
            result = self._service.protect(profile, input_text)
        except Exception as exc:  # noqa: BLE001
            self._handle_error('protect_failed', exc)
            return
        duration_ms = int((perf_counter() - start) * 1000)
        self._view.set_output_text(result)
        self._view.set_status_message('Protection applied.')
        self._log.log(
            'info',
            'protect',
            duration_ms=duration_ms,
            input_len=len(input_text),
            output_len=len(result),
            steps=len(profile.pipeline),
        )
        self._view.update_log(self._log.tail_text())

    def on_clear(self) -> None:
        """Clear output and reset status."""
        self._view.set_output_text('')
        self._view.set_status_message('Cleared.')
        self._log.log('info', 'protect_clear')
        self._view.update_log(self._log.tail_text())

    def on_copy(self) -> None:
        """Update status after copy action."""
        self._view.set_status_message('Copied to clipboard.')
        self._log.log('info', 'protect_copy')
        self._view.update_log(self._log.tail_text())

    def _handle_error(self, event: str, exc: Exception) -> None:
        self._log.log('error', event, error_type=exc.__class__.__name__)
        self._view.show_error('Operation failed. See logs for details.')
        self._view.update_log(self._log.tail_text())
