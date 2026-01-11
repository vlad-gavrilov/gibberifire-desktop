set shell := ["bash", "-eu", "-o", "pipefail", "-c"]
set dotenv-load := false

REMOTE := "origin"
BRANCH := "master"
PACKAGE := "gibberifire_desktop"

default:
  @just --list

# Helpers

current-version:
  @python -c 'import tomllib; d=tomllib.load(open("pyproject.toml","rb")); print(d["project"]["version"])'

ensure-clean:
  @test -z "$(git status --porcelain)" || (echo "Working tree is not clean. Commit/stash changes first." && exit 1)

ensure-branch:
  @test "$(git rev-parse --abbrev-ref HEAD)" = "{{BRANCH}}" || (echo "Not on {{BRANCH}}. Switch branch first." && exit 1)

# Dev commands

lint:
  uv run ruff check .
format:
  uv run ruff format .

test:
  uv run pytest -q

run:
  uv run python -m gibberifire_desktop

build:
  uv build
  @ls -lah dist || true

build-app:
  uv run pyinstaller packaging/pyinstaller.spec
  @ls -lah dist || true

clean:
  rm -rf dist build *.egg-info .pytest_cache .ruff_cache

# Smoke tests

smoke-wheel: build
  rm -rf .venv-smoke
  python -m venv .venv-smoke
  .venv-smoke/bin/pip install -U pip
  .venv-smoke/bin/pip install dist/*.whl
  .venv-smoke/bin/python -c "import {{PACKAGE}}; print('import ok:', {{PACKAGE}}.__version__ if hasattr({{PACKAGE}}, '__version__') else 'no __version__')"
  .venv-smoke/bin/python -c "from {{PACKAGE}}.app import main; print('app ok:', callable(main))"
  @echo "wheel smoke ok"

smoke-sdist: build
  rm -rf .venv-smoke
  python -m venv .venv-smoke
  .venv-smoke/bin/pip install -U pip
  .venv-smoke/bin/pip install dist/*.tar.gz
  .venv-smoke/bin/python -c "import {{PACKAGE}}; print('import ok (sdist):', {{PACKAGE}}.__version__ if hasattr({{PACKAGE}}, '__version__') else 'no __version__')"
  .venv-smoke/bin/python -c "from {{PACKAGE}}.app import main; print('app ok (sdist):', callable(main))"
  @echo "sdist smoke ok"

smoke: smoke-wheel smoke-sdist
  @echo "smoke ok (wheel + sdist)"

# Version bump

bump part:
  uv version --bump {{part}}
  @echo "New version: $(just current-version)"

set-version ver:
  uv version {{ver}}
  @echo "New version: $(just current-version)"

# Release workflow

commit-release:
  git add pyproject.toml
  if test -f CHANGELOG.md; then git add CHANGELOG.md; fi
  v="$(just current-version)"
  git commit -m "chore: Released v${v}"

tag-release:
  v="$(just current-version)"
  git tag -a "v${v}" -m "Release v${v}"

push-release:
  v="$(just current-version)"
  git push {{REMOTE}} {{BRANCH}}
  git push {{REMOTE}} "v${v}"

release part: ensure-clean ensure-branch
  just bump {{part}}
  just lint
  just test
  just build
  just smoke
  just commit-release
  just tag-release
  just push-release
  @echo "Release done: v$(just current-version)"

release-version ver: ensure-clean ensure-branch
  just set-version {{ver}}
  just lint
  just test
  just build
  just smoke
  just commit-release
  just tag-release
  just push-release
  @echo "Release done: v$(just current-version)"
