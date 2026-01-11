"""Thin service wrapper around the Gibberifire library."""

from __future__ import annotations

from typing import TYPE_CHECKING

from gibberifire.core.gibberifire import Gibberifire

if TYPE_CHECKING:
    from gibberifire.core.models import Profile


class GibberifireService:
    """Provide text operations via Gibberifire."""

    @staticmethod
    def protect(profile: Profile, text: str) -> str:
        """Return protected text for the given profile."""
        return Gibberifire(profile=profile).protect(text)

    @staticmethod
    def clean(profile: Profile, text: str) -> str:
        """Return cleaned text for the given profile."""
        return Gibberifire(profile=profile).clean(text)

    @staticmethod
    def detect(profile: Profile, text: str) -> bool:
        """Return True if the given text is protected for the profile."""
        return Gibberifire(profile=profile).is_protected(text)
