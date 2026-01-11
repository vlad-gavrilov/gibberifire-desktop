"""Presenter for pipeline editing interactions."""

from __future__ import annotations

from gibberifire_desktop.models.profile_builder import (
    PARAMS_BY_METHOD,
    build_step_draft,
    clone_step,
    draft_from_template,
)

from .base import PipelineEditorView, PipelinePresenter, ScreenContext


class DefaultPipelinePresenter(PipelinePresenter):
    """Handle pipeline editor operations for a single screen."""

    def __init__(self, view: PipelineEditorView, context: ScreenContext) -> None:
        """Initialize the pipeline presenter."""
        self._view = view
        self._context = context

    def load_template(self, name: str) -> None:
        """Replace the current draft with a template profile."""
        try:
            new_draft = draft_from_template(name)
        except ValueError as exc:
            self._view.show_error(str(exc))
            return
        self._context.profile = new_draft
        self._sync_view()

    def add_step(self, method: str) -> None:
        """Add a new step to the pipeline."""
        if method not in PARAMS_BY_METHOD:
            self._view.show_error(f'Unknown method: {method}')
            return
        self._context.profile.steps.append(build_step_draft(method))
        self._sync_view()

    def duplicate_step(self, step_id: str) -> None:
        """Duplicate a step by id."""
        for index, step in enumerate(self._context.profile.steps):
            if step.step_id == step_id:
                self._context.profile.steps.insert(index + 1, clone_step(step))
                self._sync_view()
                return

    def remove_step(self, step_id: str) -> None:
        """Remove a step by id."""
        self._context.profile.steps = [step for step in self._context.profile.steps if step.step_id != step_id]
        self._sync_view()

    def move_step_up(self, step_id: str) -> None:
        """Move a step up by one position."""
        for index, step in enumerate(self._context.profile.steps):
            if step.step_id == step_id and index > 0:
                self._context.profile.steps[index - 1], self._context.profile.steps[index] = (
                    self._context.profile.steps[index],
                    self._context.profile.steps[index - 1],
                )
                self._sync_view()
                return

    def move_step_down(self, step_id: str) -> None:
        """Move a step down by one position."""
        for index, step in enumerate(self._context.profile.steps):
            if step.step_id == step_id and index < len(self._context.profile.steps) - 1:
                self._context.profile.steps[index + 1], self._context.profile.steps[index] = (
                    self._context.profile.steps[index],
                    self._context.profile.steps[index + 1],
                )
                self._sync_view()
                return

    def update_description(self, description: str) -> None:
        """Update the draft description."""
        self._context.profile.description = description

    def update_profile_name(self, name: str) -> None:
        """Update the draft name."""
        self._context.profile.name = name

    def _sync_view(self) -> None:
        draft = self._context.profile
        self._view.set_profile_name(draft.name)
        self._view.set_profile_description(draft.description)
        self._view.set_steps(draft.steps)
