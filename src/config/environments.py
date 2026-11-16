"""Runtime environment information.

This module collects information about the current user, operating
system, hardware architecture and Python interpreter once, at import
time, and exposes it as module-level constants.
"""

import getpass
import platform
from pathlib import Path

# Login name of the user running the process (e.g. "bilgehan").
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

# Absolute path to the project root directory. Resolved relative to this
# file's location (config/environments.py), so it remains correct
# regardless of the current working directory.
ROOT_DIRECTORY: Path = Path(__file__).resolve().parents[1]
