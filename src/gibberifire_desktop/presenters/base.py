"""Base presenter contracts for the desktop UI."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol

if TYPE_CHECKING:
    from gibberifire_desktop.models.profile_builder import PipelineStepDraft, ProfileDraft


class TextView(Protocol):
    """Common view contract for text operations."""

    def get_input_text(self) -> str:
        """Return current input text."""
        ...

    def set_output_text(self, value: str) -> None:
        """Set output text."""
        ...

    def set_status_message(self, message: str) -> None:
        """Set status message."""
        ...

    def show_error(self, message: str) -> None:
        """Show an error message."""
        ...

    def update_log(self, log_text: str) -> None:
        """Update the visible log output."""
        ...


class DetectView(Protocol):
    """View contract for detect operations."""

    def get_input_text(self) -> str:
        """Return current input text."""
        ...

    def set_detect_result(self, value: bool | None) -> None:  # noqa: FBT001
        """Set detect result state."""
        ...

    def set_status_message(self, message: str) -> None:
        """Set status message."""
        ...

    def show_error(self, message: str) -> None:
        """Show an error message."""
        ...

    def update_log(self, log_text: str) -> None:
        """Update the visible log output."""
        ...


class PipelineEditorView(Protocol):
    """View contract for pipeline editor interactions."""

    def get_profile_name(self) -> str:
        """Return the profile name."""
        ...

    def get_profile_description(self) -> str:
        """Return the profile description."""
        ...

    def get_steps(self) -> list[PipelineStepDraft]:
        """Return the current pipeline steps."""
        ...

    def set_steps(self, steps: list[PipelineStepDraft]) -> None:
        """Replace pipeline steps."""
        ...

    def set_profile_description(self, description: str) -> None:
        """Set profile description."""
        ...

    def set_profile_name(self, name: str) -> None:
        """Set profile name."""
        ...

    def show_error(self, message: str) -> None:
        """Show an error message."""
        ...


class ScreenPresenter(Protocol):
    """Presenter contract for screen lifecycle events."""

    def on_run(self) -> None:
        """Handle run action."""
        ...

    def on_clear(self) -> None:
        """Handle clear action."""
        ...

    def on_copy(self) -> None:
        """Handle copy action."""
        ...


class PipelinePresenter(Protocol):
    """Presenter contract for pipeline editor actions."""

    def load_template(self, name: str) -> None:
        """Load a template profile."""
        ...

    def add_step(self, method: str) -> None:
        """Add a pipeline step."""
        ...

    def duplicate_step(self, step_id: str) -> None:
        """Duplicate a pipeline step."""
        ...

    def remove_step(self, step_id: str) -> None:
        """Remove a pipeline step."""
        ...

    def move_step_up(self, step_id: str) -> None:
        """Move a step up."""
        ...

    def move_step_down(self, step_id: str) -> None:
        """Move a step down."""
        ...

    def update_description(self, description: str) -> None:
        """Update profile description."""
        ...

    def update_profile_name(self, name: str) -> None:
        """Update profile name."""
        ...


@dataclass(slots=True)
class ScreenContext:
    """Shared dependencies for screen presenters."""

    profile: ProfileDraft
    pipeline_view: PipelineEditorView
