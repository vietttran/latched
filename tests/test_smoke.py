"""Smoke tests — verify the package imports and basic invariants hold."""

import latched


def test_version_is_string() -> None:
    assert isinstance(latched.__version__, str)


def test_version_is_semver_shaped() -> None:
    parts = latched.__version__.split(".")
    assert len(parts) == 3
    assert all(part.isdigit() for part in parts)
