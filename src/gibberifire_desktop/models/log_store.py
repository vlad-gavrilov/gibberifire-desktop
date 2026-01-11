"""Temporary log storage for the desktop UI."""

from __future__ import annotations

import os
import tempfile
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

from PySide6.QtCore import QCoreApplication, QStandardPaths


class LogStore:
    """Write metadata logs to a temp file and keep a short in-memory tail."""

    def __init__(self, filename: str = 'gibberifire-desktop.log', max_lines: int = 200) -> None:
        """Initialize the log store."""
        self._path = self._resolve_path(filename)
        self._tail: deque[str] = deque(maxlen=max_lines)

    @staticmethod
    def _resolve_path(filename: str) -> Path:
        temp_root = ''
        if QCoreApplication.instance() is not None:
            temp_root = QStandardPaths.writableLocation(QStandardPaths.TempLocation)
        if not temp_root:
            temp_root = tempfile.gettempdir()
        safe_name = Path(filename).name.strip()
        if not safe_name:
            safe_name = 'gibberifire-desktop.log'
        suffix = str(os.getuid()) if hasattr(os, 'getuid') else 'user'
        root_path = Path(temp_root) / f'gibberifire-desktop-{suffix}'
        root_path.mkdir(parents=True, exist_ok=True)
        return root_path / safe_name

    @property
    def path(self) -> Path:
        """Return the path to the temporary log file."""
        return self._path

    def log(self, level: str, event: str, **fields: object) -> None:
        """Append a metadata log line without user text."""
        timestamp = datetime.now(timezone.utc).isoformat(timespec='seconds')  # noqa: UP017
        safe_fields = {key: value for key, value in fields.items() if value is not None}
        detail = ' '.join(f'{key}={value}' for key, value in sorted(safe_fields.items()))
        line = f'{timestamp} [{level.upper()}] {event}'
        if detail:
            line = f'{line} {detail}'

        self._tail.append(line)
        try:
            flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND
            if hasattr(os, 'O_NOFOLLOW'):
                flags |= os.O_NOFOLLOW
            fd = os.open(self._path, flags, 0o600)
            with os.fdopen(fd, 'a', encoding='utf-8') as handle:
                handle.write(f'{line}\n')
        except OSError:
            # Logging should never crash the UI
            self._tail.append(f'{timestamp} [ERROR] log_store_write_failed')

    def tail_lines(self) -> list[str]:
        """Return the current in-memory tail of log lines."""
        return list(self._tail)

    def tail_text(self) -> str:
        """Return the log tail as a single string."""
        return '\n'.join(self._tail)
