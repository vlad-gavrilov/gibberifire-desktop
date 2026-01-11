"""Main window composition for the desktop UI."""

from __future__ import annotations

import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QMainWindow, QTabWidget, QWidget

from gibberifire_desktop.models.log_store import LogStore
from gibberifire_desktop.models.profile_builder import ProfileDraft, draft_from_template, template_names
from gibberifire_desktop.presenters.base import ScreenContext
from gibberifire_desktop.presenters.clean_presenter import CleanPresenter
from gibberifire_desktop.presenters.detect_presenter import DetectPresenter
from gibberifire_desktop.presenters.pipeline_presenter import DefaultPipelinePresenter
from gibberifire_desktop.presenters.protect_presenter import ProtectPresenter

from .clean_view import CleanView
from .detect_view import DetectScreenView
from .pipeline_editor import PipelineEditor
from .protect_view import ProtectView


class MainWindow(QMainWindow):
    """Top-level application window."""

    def __init__(self) -> None:
        """Initialize the main window."""
        super().__init__()
        self.setWindowTitle('Gibberifire')

        self._log_store = LogStore()

        templates = template_names()
        default_template = 'medium' if 'medium' in templates else (templates[0] if templates else '')

        self._tabs = QTabWidget()
        self._tabs.addTab(self._build_protect_tab(templates, default_template), 'Protect')
        self._tabs.addTab(self._build_clean_tab(templates, default_template), 'Clean')
        self._tabs.addTab(self._build_detect_tab(templates, default_template), 'Detect')

        self.setCentralWidget(self._tabs)
        self._build_menu()
        self._tabs.currentChanged.connect(self._update_action_state)
        self._update_action_state()

    def _build_protect_tab(self, templates: tuple[str, ...], default_template: str) -> ProtectView:
        pipeline_panel, context = self._create_pipeline_context(templates, default_template)
        view = ProtectView(pipeline_panel)
        presenter = ProtectPresenter(view, context, self._log_store)
        view.set_presenter(presenter)
        return view

    def _build_clean_tab(self, templates: tuple[str, ...], default_template: str) -> CleanView:
        pipeline_panel, context = self._create_pipeline_context(templates, default_template)
        view = CleanView(pipeline_panel)
        presenter = CleanPresenter(view, context, self._log_store)
        view.set_presenter(presenter)
        return view

    def _build_detect_tab(self, templates: tuple[str, ...], default_template: str) -> DetectScreenView:
        pipeline_panel, context = self._create_pipeline_context(templates, default_template)
        view = DetectScreenView(pipeline_panel)
        presenter = DetectPresenter(view, context, self._log_store)
        view.set_presenter(presenter)
        return view

    def _create_pipeline_context(
        self,
        templates: tuple[str, ...],
        default_template: str,
    ) -> tuple[PipelineEditor, ScreenContext]:
        pipeline_panel = PipelineEditor(templates)
        if default_template:
            profile = draft_from_template(default_template)
        else:
            profile = ProfileDraft(name='custom', description='Custom profile', steps=[])
        context = ScreenContext(profile=profile, pipeline_view=pipeline_panel)
        pipeline_presenter = DefaultPipelinePresenter(pipeline_panel, context)
        pipeline_panel.set_presenter(pipeline_presenter)
        if default_template:
            pipeline_panel.set_template_selection(default_template)
            pipeline_presenter.load_template(default_template)
        else:
            pipeline_panel.set_profile_name(profile.name)
            pipeline_panel.set_profile_description(profile.description)
            pipeline_panel.set_steps(profile.steps)
        return pipeline_panel, context

    def _build_menu(self) -> None:
        """Create the actions menu with shortcuts."""
        actions_menu = self.menuBar().addMenu('Actions')
        view_menu = self.menuBar().addMenu('View')

        self._action_run = QAction('Run (⌘↩ in tab)', self)
        self._action_run.triggered.connect(self._on_action_run)

        self._action_copy = QAction('Copy Result (⌘⇧C in tab)', self)
        self._action_copy.triggered.connect(self._on_action_copy)

        self._action_clear = QAction('Clear (⌘L in tab)', self)
        self._action_clear.triggered.connect(self._on_action_clear)

        actions_menu.addAction(self._action_run)
        actions_menu.addAction(self._action_copy)
        actions_menu.addAction(self._action_clear)

        self._action_zoom = QAction('Zoom Window', self)
        if sys.platform == 'darwin':
            self._action_zoom.setShortcuts([QKeySequence('Ctrl+F')])
            self._action_zoom.setShortcutContext(Qt.ShortcutContext.ApplicationShortcut)
        self._action_zoom.triggered.connect(self._toggle_zoom)
        view_menu.addAction(self._action_zoom)

        self._action_full_screen = QAction('Toggle Full Screen', self)
        fullscreen_shortcuts = [QKeySequence(QKeySequence.StandardKey.FullScreen)]
        if sys.platform == 'darwin':
            fullscreen_shortcuts.append(QKeySequence('Ctrl+Meta+F'))
        self._action_full_screen.setShortcuts(fullscreen_shortcuts)
        self._action_full_screen.setShortcutContext(Qt.ShortcutContext.ApplicationShortcut)
        self._action_full_screen.triggered.connect(self._toggle_full_screen)
        view_menu.addAction(self._action_full_screen)

    def _current_view(self) -> QWidget | None:
        """Return the currently selected tab widget."""
        return self._tabs.currentWidget()

    def _on_action_run(self) -> None:
        view = self._current_view()
        if view is not None and hasattr(view, 'trigger_run'):
            view.trigger_run()

    def _on_action_copy(self) -> None:
        view = self._current_view()
        if view is not None and hasattr(view, 'trigger_copy'):
            view.trigger_copy()

    def _on_action_clear(self) -> None:
        view = self._current_view()
        if view is not None and hasattr(view, 'trigger_clear'):
            view.trigger_clear()

    def _update_action_state(self) -> None:
        view = self._current_view()
        has_copy = bool(view is not None and hasattr(view, 'trigger_copy'))
        self._action_copy.setEnabled(has_copy)

    def _toggle_full_screen(self) -> None:
        if self.windowState() & Qt.WindowState.WindowFullScreen:
            self.showNormal()
        else:
            self.showFullScreen()

    def _toggle_zoom(self) -> None:
        if self.windowState() & Qt.WindowState.WindowMaximized:
            self.showNormal()
        else:
            self.showMaximized()
