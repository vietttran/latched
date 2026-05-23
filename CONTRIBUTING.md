# Contributing to latched

Thank you for your interest in contributing!

## Setup

```bash
git clone https://github.com/yovietttran/latched.git
cd latched
uv sync --group dev
```

## Running checks

```bash
uv run ruff check src/ tests/      # lint
uv run ruff format src/ tests/     # format
uv run mypy src/latched             # type-check
uv run pytest                       # tests + coverage
```

## Pull requests

- Keep PRs focused on a single concern.
- Add or update tests for every change in behaviour.
- Ensure all CI checks pass before requesting review.

## Code style

- Formatted with `ruff format` (Black-compatible, 88-char lines).
- Linted with `ruff check`.
- Type-annotated; `mypy --strict` must pass.
