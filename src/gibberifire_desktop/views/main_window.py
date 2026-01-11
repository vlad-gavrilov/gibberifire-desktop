"""Main window composition for the desktop UI."""

from __future__ import annotations

from PySide6.QtWidgets import QMainWindow, QTabWidget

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

        tabs = QTabWidget()
        tabs.addTab(self._build_protect_tab(templates, default_template), 'Protect')
        tabs.addTab(self._build_clean_tab(templates, default_template), 'Clean')
        tabs.addTab(self._build_detect_tab(templates, default_template), 'Detect')

        self.setCentralWidget(tabs)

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
