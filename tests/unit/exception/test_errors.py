"""Unit tests for custom exception types.

Covers exception attributes and their corresponding error messages.
"""

from pathlib import Path

import pytest

from exception.errors import (
    DependencyNotFoundError,
    PageIndexError,
    PayloadCompilationError,
    PayloadCreationError,
    PayloadCredentialError,
    PayloadNotFoundError,
    PayloadObfuscationError,
    RequirementsFileNotFoundError,
    UnsupportedLogLevelError,
)


@pytest.mark.parametrize(
    ("error", "attribute", "value", "message"),
    [
        (
            UnsupportedLogLevelError("invalid"),
            "log_level",
            "invalid",
            "Unsupported log level: invalid",
        ),
        (
            DependencyNotFoundError("missing"),
            "dependency_name",
            "missing",
            "Dependency not found: missing",
        ),
        (
            PageIndexError(-1),
            "index",
            -1,
            "Invalid page index: -1",
        ),
        (
            PayloadCreationError("failed"),
            "message",
            "failed",
            "Error occurred while creating payload: failed",
        ),
        (
            PayloadObfuscationError("failed"),
            "message",
            "failed",
            "Error occurred while obfuscating payload: failed",
        ),
        (
            PayloadCompilationError("failed"),
            "message",
            "failed",
            "Error occurred while compiling payload: failed",
        ),
        (
            PayloadCredentialError("invalid credentials"),
            "message",
            "invalid credentials",
            "Payload credential error: invalid credentials",
        ),
    ],
)
def test_exception_attributes_and_messages(error: Exception, attribute: str, value: str | int, message: str):
    """Verify exception attributes and formatted messages."""
    assert getattr(error, attribute) == value
    assert str(error) == message


@pytest.mark.parametrize(
    "exception_class",
    [
        RequirementsFileNotFoundError,
        PayloadNotFoundError,
    ],
)
def test_path_exception_attributes_and_messages(exception_class: type[Exception], tmp_path: Path):
    """Verify path-based exceptions resolve and store their paths."""
    path: Path = tmp_path / "missing"
    error: Exception = exception_class(path)

    expected_path: Path = path.resolve()

    attribute = (
        "file_path"
        if exception_class is RequirementsFileNotFoundError
        else "payload_path"
    )

    assert getattr(error, attribute) == expected_path
    assert str(expected_path) in str(error)


def test_custom_exceptions_inherit_from_exception():
    """Verify all custom exceptions inherit from Exception."""
    exception_classes: list[Exception] = [
        UnsupportedLogLevelError,
        DependencyNotFoundError,
        RequirementsFileNotFoundError,
        PageIndexError,
        PayloadNotFoundError,
        PayloadCreationError,
        PayloadObfuscationError,
        PayloadCompilationError,
        PayloadCredentialError,
    ]

    assert all(issubclass(exception_class, Exception) for exception_class in exception_classes)
