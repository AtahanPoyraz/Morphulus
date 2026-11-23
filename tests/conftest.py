"""Shared pytest fixtures for payload-related tests.

Provides temporary payload paths and collections
for unit and integration tests.
"""

from pathlib import Path

import pytest


@pytest.fixture
def sample_payload(tmp_path: Path) -> Path:
    """Provide a temporary payload path."""
    payload: Path = tmp_path / "example" / "sample.payload"
    payload.parent.mkdir(parents=True, exist_ok=True)

    return payload


@pytest.fixture
def sample_payloads(tmp_path: Path) -> list[Path]:
    """Provide multiple payload paths in separate directories."""
    payloads: list[Path] = [tmp_path / f"example-{i}" / "sample.payload" for i in range(5)]

    for payload in payloads:
        payload.parent.mkdir(parents=True, exist_ok=True)

    return payloads


@pytest.fixture
def build_source(sample_payload: Path) -> Path:
    """Provide a sample payload template for build tests."""
    sample_payload.write_text(
        (
            "#// Sample payload for inspection testing\n"
            "#// Verifies metadata extraction\n"
            "\n"
            "import json\n"
            "import os\n"
            "import pathlib\n"
            "\n"
            "CONFIG_PATH = '${CONFIG_PATH}'\n"
            "OUTPUT_NAME = '${OUTPUT_NAME}'\n"
        ),
        encoding="utf-8",
    )

    return sample_payload


@pytest.fixture
def obfuscated_payload(tmp_path: Path) -> Path:
    """Provide a sample obfuscated payload directory."""
    payload_directory: Path = tmp_path / "obfuscated"
    runtime_directory: Path = payload_directory / "pyarmor_runtime_000000"

    runtime_directory.mkdir(parents=True)

    (payload_directory / "sample.py").write_text(
        "import json\nprint('Sample payload')\n",
        encoding="utf-8",
    )

    return payload_directory


@pytest.fixture
def sample_icon(tmp_path: Path) -> Path:
    """Provide a sample executable icon."""
    icon_path: Path = tmp_path / "sample.ico"
    icon_path.write_bytes(b"mock icon")

    return icon_path
