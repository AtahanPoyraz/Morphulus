"""Custom exception types.

Defines the exception hierarchy raised across the payload lifecycle:
logging, dependency resolution, payload lookup, creation, obfuscation
and compilation.
"""

from pathlib import Path


class UnsupportedLogLevelError(Exception):
    """Raised when an unsupported log level is encountered.

    Attributes:
        log_level: The unsupported log level.
    """

    def __init__(self, log_level: str):
        """Initialize the error with the unsupported log level.

        Args:
            log_level: The log level that is not supported.
        """
        self.log_level: str = log_level
        super().__init__(f"Unsupported log level: {self.log_level}")


class DependencyNotFoundError(Exception):
    """Raised when a required external dependency cannot be located.

    Attributes:
        dependency_name: Name of the missing dependency.
    """

    def __init__(self, dependency_name: str):
        """Initialize the error with the missing dependency's name.

        Args:
            dependency_name: Name of the dependency that was not found.
        """
        self.dependency_name: str = dependency_name
        super().__init__(f"Dependency not found: {self.dependency_name}")


class RequirementsFileNotFoundError(Exception):
    """Raised when the requirements.txt file is missing.

    Attributes:
        file_path: Path where the requirements.txt file was expected.
    """

    def __init__(self, file_path: str | Path):
        """Initialize the error with the missing file's path.

        Args:
            file_path: Path where the requirements.txt file was expected.
        """
        self.file_path: Path = Path(file_path).resolve()
        super().__init__(f"requirements.txt file not found at path: {self.file_path}")


class PageIndexError(Exception):
    """Raised when the requested page index is invalid.

    Attributes:
        index: The invalid page index provided.
    """

    def __init__(self, index: int) -> None:
        """Initialize the error with the invalid page index.

        Args:
            index: The invalid page index provided.
        """
        self.index: int = index
        super().__init__(f"Invalid page index: {self.index}")


class PayloadNotFoundError(Exception):
    """Raised when a payload does not exist at the expected path.

    Attributes:
        payload_path: Path where the payload was expected.
    """

    def __init__(self, payload_path: str | Path):
        """Initialize the error with the missing payload's path.

        Args:
            payload_path: Path where the payload was expected to be.
        """
        self.payload_path: Path = Path(payload_path).resolve()
        super().__init__(f"Payload not found at path: {self.payload_path}")


class PayloadCreationError(Exception):
    """Raised when payload creation fails.

    Attributes:
        message: Human-readable description of the failure.
    """

    def __init__(self, message: str):
        """Initialize the error with a descriptive message.

        Args:
            message: Description of what went wrong during creation.
        """
        self.message: str = message
        super().__init__(f"Error occurred while creating payload: {self.message}")


class PayloadObfuscationError(Exception):
    """Raised when payload obfuscation fails.

    Attributes:
        message: Human-readable description of the failure.
    """

    def __init__(self, message: str):
        """Initialize the error with a descriptive message.

        Args:
            message: Description of what went wrong during obfuscation.
        """
        self.message: str = message
        super().__init__(f"Error occurred while obfuscating payload: {self.message}")


class PayloadCompilationError(Exception):
    """Raised when payload compilation fails.

    Attributes:
        message: Human-readable description of the failure.
    """

    def __init__(self, message: str):
        """Initialize the error with a descriptive message.

        Args:
            message: Description of what went wrong during compilation.
        """
        self.message: str = message
        super().__init__(f"Error occurred while compiling payload: {self.message}")


class PayloadCredentialError(Exception):
    """Raised when payload credentials are invalid or missing.

    Attributes:
        message: Human-readable description of the credential issue.
    """

    def __init__(self, message: str):
        """Initialize the error with a descriptive message.

        Args:
            message: Description of what went wrong with the credentials.
        """
        self.message: str = message
        super().__init__(f"Payload credential error: {self.message}")
