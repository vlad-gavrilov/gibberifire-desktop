"""Qt style sheet for the Gibberifire desktop UI."""

from __future__ import annotations

APP_QSS = """
* {
    font-family: "SF Pro Text", "Helvetica Neue", "Arial";
    font-size: 13px;
    color: #2B2B2B;
}

QMainWindow {
    background: #FFFFFF;
}

QScrollArea {
    background: #FFFFFF;
    border: none;
}

QScrollArea > QWidget {
    background: #FFFFFF;
}

QTabWidget::pane {
    border: 1px solid #E6E6E6;
    top: -1px;
    background: #FFFFFF;
    border-radius: 0px;
}

QTabBar::tab {
    background: #F4F4F4;
    color: #4A4A4A;
    border: 1px solid #E6E6E6;
    border-bottom: none;
    padding: 6px 12px;
    margin-right: 4px;
    border-top-left-radius: 0px;
    border-top-right-radius: 0px;
}

QTabBar::tab:selected {
    background: #FFFFFF;
    border: 1px solid #E6E6E6;
    border-bottom-color: #FFFFFF;
    color: #2B2B2B;
}

QFrame {
    background: #FAFAFA;
    border: 1px solid #E6E6E6;
    border-radius: 0px;
}

QFrame[role="field-group"] {
    background: #FAFAFA;
    border: 1px solid #E2E2E2;
    border-radius: 0px;
}

QLabel[role="field-label"] {
    color: #6B6B6B;
    padding: 4px 6px;
    border-bottom: 1px solid #E6E6E6;
}

QLabel[role="field-help"] {
    color: #7A7A7A;
    padding: 4px 6px 6px 6px;
}

QPlainTextEdit {
    background: #FFFFFF;
    border: 1px solid #E2E2E2;
    border-radius: 0px;
    padding: 6px;
    color: #2B2B2B;
    selection-background-color: #D6D6D6;
    selection-color: #2B2B2B;
}

QPlainTextEdit::viewport {
    background: #FFFFFF;
}

QPlainTextEdit[role="field"] {
    background: #FFFFFF;
    border: none;
    border-radius: 0px;
}

QPlainTextEdit[role="log"] {
    font-family: "SF Mono", "Menlo", "Monaco";
    font-size: 11px;
    color: #5A5A5A;
}

QListWidget,
QComboBox,
QSpinBox,
QDoubleSpinBox {
    background: #FFFFFF;
    border: 1px solid #E2E2E2;
    border-radius: 0px;
    padding: 2px 6px;
    color: #2B2B2B;
    min-height: 30px;
}

QListWidget::viewport {
    background: #FFFFFF;
}

QAbstractItemView {
    background: #FFFFFF;
    border: 1px solid #E2E2E2;
    color: #2B2B2B;
}

QComboBox::drop-down {
    border: none;
}

QComboBox[role="field"],
QListWidget[role="field"],
QSpinBox[role="field"],
QDoubleSpinBox[role="field"] {
    background: #FFFFFF;
    border: none;
    border-radius: 0px;
}

QPushButton {
    background: #F4F4F4;
    color: #2B2B2B;
    border: 1px solid #DADADA;
    border-radius: 0px;
    padding: 6px 12px;
    min-height: 30px;
}

QPushButton:hover {
    background: #EEEEEE;
}

QPushButton:pressed {
    background: #E0E0E0;
}

QPushButton:disabled {
    background: #F2F2F2;
    color: #9A9A9A;
}

QPushButton[variant="primary"] {
    background: #E7E7E7;
    color: #2B2B2B;
    border: 1px solid #D0D0D0;
    font-weight: 600;
}

QPushButton[variant="primary"]:hover {
    background: #DEDEDE;
}

QPushButton[variant="primary"]:pressed {
    background: #D6D6D6;
}

QPushButton[variant="secondary"] {
    background: #F4F4F4;
    color: #2B2B2B;
    border: 1px solid #DADADA;
}

QLabel[section="true"] {
    font-weight: 600;
    font-size: 13px;
}

QLabel[status="neutral"] {
    color: #6B6B6B;
}

QLabel[status="info"] {
    color: #2B2B2B;
}

QLabel[status="error"] {
    color: #5B5B5B;
    font-weight: 600;
}

QLabel[result="neutral"] {
    color: #6B6B6B;
}

QLabel[result="positive"] {
    color: #2B2B2B;
    font-weight: 600;
}

QLabel[result="negative"] {
    color: #2B2B2B;
    font-weight: 600;
}

QScrollBar:vertical {
    background: #FFFFFF;
    width: 8px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background: #D0D0D0;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background: #FFFFFF;
    height: 8px;
    margin: 0px;
}

QScrollBar::handle:horizontal {
    background: #D0D0D0;
    min-width: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0px;
}
"""
