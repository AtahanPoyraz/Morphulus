"""Runtime environment information.

This module collects information about the current user, operating
system, hardware architecture and Python interpreter once, at import
time, and exposes it as module-level constants.
"""

import getpass
import platform
from pathlib import Path

# Resolved from environment variables (LOGNAME, USER, LNAME, USERNAME)
# with a fallback to the system password database.
USER_NAME: str = getpass.getuser()

# Operating system name (e.g. "Linux", "Windows", "Darwin").
OS_NAME: str = platform.system()

# Detailed OS build string (e.g. "#1 SMP PREEMPT_DYNAMIC Debian ..."
# on Linux, "10.0.22631" on Windows). Format varies by platform.
OS_VERSION: str = platform.version()

# OS release identifier (e.g. "6.12.0-amd64" on Linux, "11" on Windows).
OS_RELEASE: str = platform.release()

# Hardware architecture (e.g. "x86_64", "AMD64", "arm64").
MACHINE: str = platform.machine()

# Version of the running Python interpreter (e.g. "3.12.4").
PYTHON_VERSION: str = platform.python_version()

# Absolute path to the project root directory.
ROOT_DIRECTORY: Path = Path(__file__).resolve().parents[2]

# Absolute path to the compiled payload directory.
COMPILED_DIRECTORY: Path = ROOT_DIRECTORY / "dist" / "compiled"

# Absolute path to the generated payload directory.
GENERATED_DIRECTORY: Path = ROOT_DIRECTORY / "dist" / "generated"

# Absolute path to the obfuscated payload directory.
OBFUSCATED_DIRECTORY: Path = ROOT_DIRECTORY / "dist" / "obfuscated"
