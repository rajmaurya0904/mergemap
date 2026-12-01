"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import mergemap


def test_version_is_set() -> None:
    assert mergemap.__version__
