"""Terminal output styling primitives.

This module provides ANSI color codes, log level tags and the
interactive shell prompt strings used across the application.
"""

from enum import Enum

from config.constants import TOOL_NAME
from config.environments import USER_NAME


class Color(Enum):
    """ANSI escape sequences for terminal foreground colors.

    Each color is available in a standard (``3x``) and a bright (``9x``)
    variant. Colored output must be terminated with ``Color.RESET``;
    otherwise the color persists for all subsequent terminal output.

    Attributes:
        RED: Standard red foreground.
        BRIGHT_RED: Bright red foreground.
        GREEN: Standard green foreground.
        BRIGHT_GREEN: Bright green foreground.
        YELLOW: Standard yellow foreground.
        BRIGHT_YELLOW: Bright yellow foreground.
        BLUE: Standard blue foreground.
        BRIGHT_BLUE: Bright blue foreground.
        MAGENTA: Standard magenta foreground.
        BRIGHT_MAGENTA: Bright magenta foreground.
        CYAN: Standard cyan foreground.
        BRIGHT_CYAN: Bright cyan foreground.
        WHITE: Standard white foreground.
        BRIGHT_WHITE: Bright white foreground.
        RESET: Resets all text attributes to the terminal default.
    """

    RED = "\033[31m"
    BRIGHT_RED = "\033[91m"

    GREEN = "\033[32m"
    BRIGHT_GREEN = "\033[92m"

    YELLOW = "\033[33m"
    BRIGHT_YELLOW = "\033[93m"

    BLUE = "\033[34m"
    BRIGHT_BLUE = "\033[94m"

    MAGENTA = "\033[35m"
    BRIGHT_MAGENTA = "\033[95m"

    CYAN = "\033[36m"
    BRIGHT_CYAN = "\033[96m"

    WHITE = "\033[37m"
    BRIGHT_WHITE = "\033[97m"

    RESET = "\033[0m"

    def __str__(self) -> str:
        """Return the raw ANSI escape sequence.

        Enables direct interpolation of members in f-strings
        (``f"{Color.RED}"``) without accessing ``.value``.

        Returns:
            The ANSI escape sequence associated with the member.
        """
        return self.value


class LogLevel(Enum):
    """Severity tags prepended to log messages.

    Attributes:
        SUCCESS: An operation completed successfully.
        DEBUG: Diagnostic information intended for development.
        INFO: General informational message.
        WARNING: A non-fatal condition that requires attention.
        NOTICE: A significant event worth highlighting.
        ERROR: An operation failed.
    """

    SUCCESS = "[+]"
    DEBUG = "[*]"
    INFO = "[i]"
    WARNING = "[!]"
    NOTICE = "[#]"
    ERROR = "[x]"

    def __str__(self) -> str:
        """Return the tag string of the log level.

        Returns:
            The tag associated with the member, e.g. ``"[+]"``.
        """
        return self.value


# First line of the interactive prompt, rendered as "╭──{user@tool}".
# Identifies the current user and tool. Doubled braces ("{{", "}}") are
# f-string escapes that emit literal "{" and "}" characters.
PROMPT_HEADER: str = (
    f"╭{Color.BRIGHT_CYAN}─{Color.CYAN}─{Color.BRIGHT_BLUE}"
    f"{{{Color.BRIGHT_CYAN}{USER_NAME}@{TOOL_NAME}{Color.BRIGHT_BLUE}}}"
    f"{Color.RESET}"
)

# Second line of the interactive prompt, rendered as "╰──> ".
# Intended to be passed to input(); the trailing space separates
# the prompt from user input.
INPUT_PROMPT: str = (
    f"╰{Color.BRIGHT_CYAN}─{Color.CYAN}─{Color.BRIGHT_BLUE}>{Color.RESET} "
)
