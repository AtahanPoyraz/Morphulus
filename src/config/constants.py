"""Application metadata and static constants.

This module defines the tool's identity, version, authorship and
repository information, along with the ASCII banner displayed at
startup.
"""

# Display name of the tool, used in the prompt and startup output.
TOOL_NAME: str = "Morphulus"

# Current release version, following Semantic Versioning
# (MAJOR.MINOR.PATCH) with a "v" prefix.
TOOL_VERSION: str = "v26.11.2"

# Author's display name and contact address.
AUTHOR: str = "AtahanPoyraz"
AUTHOR_EMAIL: str = "atahanpoyraz@gmail.com"

# Public source code repository of the project.
REPOSITORY_URL: str = "https://github.com/AtahanPoyraz/Morphulus"

# ASCII art banner displayed at startup. Defined as a raw string so that
# backslashes in the artwork are not interpreted as escape sequences.
# Begins with a newline to separate the banner from preceding output.
BANNER: str = r"""
    __  _______  ____  ____  __  ____  ____    __  _______
   /  |/  / __ \/ __ \/ __ \/ / / / / / / /   / / / / ___/
  / /|_/ / / / / /_/ / /_/ / /_/ / / / / /   / / / /\__ \
 / /  / / /_/ / _, _/ ____/ __  / /_/ / /___/ /_/ /___/ /
/_/  /_/\____/_/ |_/_/   /_/ /_/\____/_____/\____//____/
"""

# Regex pattern for validating payload identifiers.
PAYLOAD_IDENTIFIER_PATTERN: str = r"[a-zA-Z0-9_.-]+(?:[\\/][a-zA-Z0-9_.-]+)*"

# Number of payloads displayed per page in the main menu.
PAGE_SIZE: int = 4
