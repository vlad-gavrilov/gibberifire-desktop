# Gibberifire Desktop

Desktop UI wrapper over the [Gibberifire](https://github.com/vlad-gavrilov/gibberifire) library. It exposes the same Protect, Clean, and Detect functionality as the CLI with an interactive pipeline editor.

## Features
- Three tabs: Protect, Clean, Detect
- Pipeline editor with add/remove/duplicate/reorder and per-step params
- Profiles are built dynamically in the UI (no config file read)
- Never log user content
- Passive View MVP (views are dumb, presenters own logic and call services)

## Requirements
- Python 3.10+
- macOS

## Run locally
```bash
python -m pip install -e .
python -m gibberifire_desktop
```

## Development
```bash
python -m pip install -e ".[dev]"
just lint
just format
just test
```

## Build a macOS .app
```bash
python -m pip install -e ".[dev]"
pyinstaller packaging/pyinstaller.spec
open dist/Gibberifire.app
```

## Project structure
- `src/gibberifire_desktop/` contains UI code (`models/`, `presenters/`, `views/`)
- `tests/` contains pytest unit tests
- `docs/` contains release notes and workflow docs
