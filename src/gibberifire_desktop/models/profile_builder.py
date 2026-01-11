"""Helpers for building profiles dynamically from UI state."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING
from uuid import uuid4

from gibberifire.core.models import (
    DEFAULT_PROFILES,
    BaseMethodParams,
    BidiParams,
    CombiningParams,
    EncodingParams,
    HomoglyphParams,
    PipelineStep,
    Profile,
    ZWSPParams,
)

if TYPE_CHECKING:
    from collections.abc import Iterable

PARAMS_BY_METHOD: dict[str, type[BaseMethodParams]] = {
    'zwsp': ZWSPParams,
    'homoglyph': HomoglyphParams,
    'combining': CombiningParams,
    'bidi': BidiParams,
    'encoding': EncodingParams,
}


@dataclass(slots=True)
class PipelineStepDraft:
    """Editable pipeline step for UI use."""

    step_id: str
    method: str
    params: BaseMethodParams


@dataclass(slots=True)
class ProfileDraft:
    """Editable profile for UI use."""

    name: str
    description: str
    steps: list[PipelineStepDraft] = field(default_factory=list)


def template_names() -> tuple[str, ...]:
    """Return available template profile names."""
    return tuple(DEFAULT_PROFILES.keys())


def create_default_params(method: str) -> BaseMethodParams:
    """Create default params for a given method name."""
    params_class = PARAMS_BY_METHOD.get(method, BaseMethodParams)
    return params_class()


def build_step_draft(method: str, params: BaseMethodParams | None = None) -> PipelineStepDraft:
    """Create a new editable step draft."""
    step_params = params.model_copy(deep=True) if params else create_default_params(method)
    return PipelineStepDraft(step_id=uuid4().hex, method=method, params=step_params)


def draft_from_profile(name: str, profile: Profile) -> ProfileDraft:
    """Convert a Profile into a ProfileDraft suitable for editing."""
    steps = [build_step_draft(step.method, step.params) for step in profile.pipeline]
    return ProfileDraft(name=name, description=profile.description, steps=steps)


def draft_from_template(name: str) -> ProfileDraft:
    """Clone a template profile from DEFAULT_PROFILES into a draft."""
    if name not in DEFAULT_PROFILES:
        message = f'Unknown template profile: {name}'
        raise ValueError(message)
    return draft_from_profile(name, DEFAULT_PROFILES[name])


def clone_step(step: PipelineStepDraft) -> PipelineStepDraft:
    """Create a deep copy of a step draft with a new id."""
    return build_step_draft(step.method, step.params)


def build_profile(draft: ProfileDraft) -> Profile:
    """Build a Profile from a draft without touching any files."""
    steps = [PipelineStep(method=step.method, params=step.params.model_copy(deep=True)) for step in draft.steps]
    return Profile(description=draft.description, pipeline=steps)


def build_profile_from_steps(description: str, steps: Iterable[PipelineStepDraft]) -> Profile:
    """Build a Profile from an iterable of step drafts."""
    pipeline = [PipelineStep(method=step.method, params=step.params.model_copy(deep=True)) for step in steps]
    return Profile(description=description, pipeline=pipeline)
