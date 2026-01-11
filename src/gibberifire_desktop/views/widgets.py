"""Shared view widgets for the desktop UI."""

from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)


@dataclass(slots=True)
class TextPanel:
    """Bundle input/output widgets with labels and actions."""

    container: QWidget
    input_label: QLabel
    input_text: QPlainTextEdit
    output_label: QLabel
    output_text: QPlainTextEdit
    run_button: QPushButton
    copy_button: QPushButton
    clear_button: QPushButton
    status_label: QLabel


def _build_field_group(label_text: str, field: QPlainTextEdit) -> tuple[QFrame, QLabel]:
    """Build a labeled field group."""
    group = QFrame()
    group.setProperty('role', 'field-group')
    layout = QVBoxLayout(group)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setSpacing(0)

    label = QLabel(label_text)
    label.setProperty('role', 'field-label')
    field.setProperty('role', 'field')

    layout.addWidget(label)
    layout.addWidget(field)
    return group, label


def build_text_panel(run_label: str) -> TextPanel:
    """Create the shared text panel layout used by Protect and Clean screens."""
    container = QWidget()
    root = QVBoxLayout(container)
    root.setContentsMargins(20, 20, 20, 20)
    root.setSpacing(12)

    input_text = QPlainTextEdit()
    input_text.setPlaceholderText('Paste text here')
    input_text.setMinimumHeight(160)

    output_text = QPlainTextEdit()
    output_text.setReadOnly(True)
    output_text.setMinimumHeight(160)

    input_group, input_label = _build_field_group('Input', input_text)
    output_group, output_label = _build_field_group('Output', output_text)

    button_row = QHBoxLayout()
    run_button = QPushButton(run_label)
    run_button.setProperty('variant', 'primary')
    copy_button = QPushButton('Copy Result')
    copy_button.setProperty('variant', 'secondary')
    clear_button = QPushButton('Clear')
    clear_button.setProperty('variant', 'secondary')
    button_row.addWidget(run_button)
    button_row.addStretch(1)
    button_row.addWidget(copy_button)
    button_row.addWidget(clear_button)

    status_label = QLabel('')
    status_label.setProperty('status', 'neutral')

    root.addWidget(input_group)
    root.addWidget(output_group)
    root.addLayout(button_row)
    root.addWidget(status_label)

    return TextPanel(
        container=container,
        input_label=input_label,
        input_text=input_text,
        output_label=output_label,
        output_text=output_text,
        run_button=run_button,
        copy_button=copy_button,
        clear_button=clear_button,
        status_label=status_label,
    )


@dataclass(slots=True)
class LogPanel:
    """Bundle log display widgets."""

    container: QWidget
    title: QLabel
    log_text: QPlainTextEdit


def build_log_panel() -> LogPanel:
    """Create a read-only log display panel."""
    container = QFrame()
    container.setFrameShape(QFrame.StyledPanel)
    layout = QVBoxLayout(container)
    layout.setContentsMargins(12, 12, 12, 12)
    layout.setSpacing(8)

    title = QLabel('Log')
    log_text = QPlainTextEdit()
    log_text.setReadOnly(True)
    log_text.setMinimumHeight(120)
    log_text.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
    log_text.setProperty('role', 'log')

    layout.addWidget(title)
    layout.addWidget(log_text)

    return LogPanel(container=container, title=title, log_text=log_text)


@dataclass(slots=True)
class DetectPanel:
    """Bundle widgets for the detect screen."""

    container: QWidget
    input_label: QLabel
    input_text: QPlainTextEdit
    run_button: QPushButton
    clear_button: QPushButton
    status_label: QLabel
    result_label: QLabel


def build_detect_panel() -> DetectPanel:
    """Create widgets for detect screen."""
    container = QWidget()
    root = QVBoxLayout(container)
    root.setContentsMargins(20, 20, 20, 20)
    root.setSpacing(12)

    input_text = QPlainTextEdit()
    input_text.setPlaceholderText('Paste text here')
    input_text.setMinimumHeight(200)
    input_group, input_label = _build_field_group('Input', input_text)

    button_row = QHBoxLayout()
    run_button = QPushButton('Detect')
    run_button.setProperty('variant', 'primary')
    clear_button = QPushButton('Clear')
    clear_button.setProperty('variant', 'secondary')
    button_row.addWidget(run_button)
    button_row.addStretch(1)
    button_row.addWidget(clear_button)

    result_label = QLabel('No result yet')
    result_label.setAlignment(Qt.AlignmentFlag.AlignLeft)
    result_label.setProperty('result', 'neutral')

    status_label = QLabel('')
    status_label.setProperty('status', 'neutral')

    root.addWidget(input_group)
    root.addLayout(button_row)
    root.addWidget(result_label)
    root.addWidget(status_label)

    return DetectPanel(
        container=container,
        input_label=input_label,
        input_text=input_text,
        run_button=run_button,
        clear_button=clear_button,
        status_label=status_label,
        result_label=result_label,
    )
