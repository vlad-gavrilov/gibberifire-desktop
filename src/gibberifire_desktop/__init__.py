"""Desktop UI package for Gibberifire."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version('gibberifire-desktop')
except PackageNotFoundError:
    __version__ = '0.0.0'
