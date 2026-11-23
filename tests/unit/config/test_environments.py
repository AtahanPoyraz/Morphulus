"""Unit tests for runtime environment configuration.

Verifies that environment constants are initialized with the
expected project-specific values.
"""

from pathlib import Path

from config import environments


def test_root_directory():
    """Verify that ROOT_DIRECTORY points to the project root directory."""
    assert environments.ROOT_DIRECTORY == Path(__file__).resolve().parents[3]
