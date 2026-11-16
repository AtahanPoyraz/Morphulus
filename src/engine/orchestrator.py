"""Manage payload discovery, configuration, and generation workflows.

Provides the PayloadController class for navigating available payloads,
managing placeholder values, validating user input, and coordinating
payload creation, obfuscation, and compilation.
"""

import os
import re
import sys
import time
from collections.abc import Callable
from pathlib import Path

from config.constants import PAGE_SIZE, PAYLOAD_IDENTIFIER_PATTERN, TOOL_NAME
from config.styles import INPUT_PROMPT, PROMPT_HEADER, Color, LogLevel
from engine.builder import compile_payload, create_payload, obfuscate_payload
from engine.explorer import (
    fetch_payload_by_identifier,
    fetch_payload_by_index,
    fetch_payloads_by_page,
)
from engine.parser import (
    extract_descriptions,
    extract_placeholders,
    extract_requirements,
)
from engine.renderer import (
    render_main_help,
    render_main_menu,
    render_preparation_help,
    render_preparation_menu,
)
from util import console


class PayloadController:
    """Manage the interactive payload discovery and generation process.

    Provides an interface for browsing available payload templates,
    selecting payloads by identifier or index, configuring required
    placeholders, and initiating the payload generation pipeline.

    The controller coordinates the explorer, parser, renderer, and builder
    modules to provide a complete command-line workflow. It also handles
    user input validation, command normalization, navigation, and error
    notifications.

    Attributes:
        __directory: Absolute path to the directory containing payload
            templates.
    """

    def __init__(self, directory: str | Path) -> None:
        """Initialize the payload controller.

        Resolves and stores the directory containing the available payload
        templates. The resolved path is used by subsequent discovery and
        selection operations.

        Args:
            directory: Path to the directory containing payload templates.
        """
        self.__directory: Path = Path(directory).resolve()

    def prepare(self, payload: str | Path) -> None:
        """Configure and generate an executable from a selected payload.

        Loads the selected payload template, extracts its required placeholders,
        and initializes the corresponding configuration variables.

        Starts an interactive preparation interface where the user can assign
        values to placeholders, access help information, or return to the
        payload selection menu.

        Once all required placeholders have been configured, the method
        collects the executable name, optional icon, and output directory.
        It then coordinates the payload generation pipeline by creating the
        source file, obfuscating it with PyArmor, and compiling it into a
        standalone executable using PyInstaller.

        Terminates the application after successful compilation.

        Args:
            payload: Path to the selected payload template.

        Raises:
            Payload-related exceptions propagated by the parser and builder
                modules when payload processing or compilation fails.
        """
        payload_path: Path = Path(payload).resolve()

        placeholders: list[str] = extract_placeholders(payload_path)
        if not placeholders:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Payload ({payload_path}) is not in the appropriate format.",
            )

        variables: dict[str, str | None] = self._load_variables(placeholders)

        while True:
            render_preparation_menu(payload=payload_path, variables=variables)

            print(PROMPT_HEADER)
            option: str = input(INPUT_PROMPT)

            match self._normalize_option(option):
                case "set":
                    parts: list[str] = option.strip().split(maxsplit=2)

                    if len(parts) != 3:
                        console.log(
                            log_level=LogLevel.WARNING,
                            message="Invalid command format. Usage: set <placeholder> <value>",
                        )

                        time.sleep(1)
                        continue

                    key: str = parts[1].upper()

                    if key in variables:
                        variables[key] = parts[2].strip()

                    else:
                        console.log(
                            log_level=LogLevel.WARNING,
                            message=f"Unknown placeholder: {parts[1]}",
                        )

                        time.sleep(1)
                        continue

                case "generate":
                    if any(value is None for value in variables.values()):
                        console.log(
                            log_level=LogLevel.WARNING,
                            message="Please set all required variables before generating the payload.",
                        )

                        time.sleep(1)
                        continue

                    name: str = self._validate_input(
                        prompt=f"{Color.BRIGHT_GREEN}{LogLevel.SUCCESS}{Color.RESET} Enter the name for payload: ",
                        condition=lambda x: len(x) > 0,
                        failure_message="Payload name must contain at least one character.",
                    )

                    icon: str = self._validate_input(
                        prompt=f"{Color.BRIGHT_GREEN}{LogLevel.SUCCESS}{Color.RESET} Enter the icon for payload (optional): ",
                        condition=lambda x: not x or Path(x).is_file(),
                        failure_message="Payload icon file not found in specified path.",
                    )

                    output: str = self._validate_input(
                        prompt=f"{Color.BRIGHT_GREEN}{LogLevel.SUCCESS}{Color.RESET} Enter the path for payload (default: {TOOL_NAME}{os.sep}dist{os.sep}compiled{os.sep}{name}): ",
                        condition=lambda x: (
                            not x or not Path(x).exists() or Path(x).is_dir()
                        ),
                        failure_message="Payload path invalid or specified directory missing.",
                    )

                    console.clear()
                    print("----------------------------------------------------------")

                    created_payload_path: Path = create_payload(
                        source=payload_path,
                        name=name,
                        variables=variables,
                    )

                    obfuscated_payload_path: Path = obfuscate_payload(
                        source=created_payload_path, name=name
                    )

                    compiled_payload_path: Path = compile_payload(
                        source=obfuscated_payload_path,
                        name=name,
                        requirements=extract_requirements(payload),
                        icon=icon,
                        output=output,
                    )

                    print("----------------------------------------------------------")
                    console.log(
                        log_level=LogLevel.NOTICE,
                        message=f"Payload build completed successfully!\nSaved to: {compiled_payload_path}",
                    )

                    sys.exit(0)

                case "help":
                    render_preparation_help()

                case "back":
                    return

                case "exit":
                    console.exit(
                        log_level=LogLevel.NOTICE, message=f"Signed out of {TOOL_NAME}."
                    )

                case _:
                    self._handle_invalid_input(message="Please enter a valid input.")

    def execute(self) -> None:
        """Run the interactive payload discovery and selection interface.

        Continuously retrieves available payload templates, organizes them
        into pages, extracts their descriptions, and renders the main menu.

        Supports interactive commands for:
            - Selecting a payload by its identifier or numerical index.
            - Navigating between available payload pages.
            - Displaying command usage and help information.
            - Exiting the application.

        When a valid payload is selected, delegates its configuration and
        generation workflow to the prepare() method.

        The interface continues running until the user exits the application
        or a payload generation workflow terminates the process.
        """
        current_page: int = 1

        while True:
            payloads_by_page: dict[int, list[Path]] = fetch_payloads_by_page(
                self.__directory, per_page=PAGE_SIZE
            )

            total_pages: int = len(payloads_by_page)
            total_payloads: int = sum(map(len, payloads_by_page.values()))

            payloads: list[Path] = payloads_by_page.get(current_page, [])
            descriptions: dict[Path, list[str]] = extract_descriptions(payloads)

            render_main_menu(
                payloads=payloads,
                descriptions=descriptions,
                total_pages=total_pages,
                page=current_page,
                start=(current_page - 1) * PAGE_SIZE + 1,
            )

            print(PROMPT_HEADER)
            option: str = input(INPUT_PROMPT)

            match self._normalize_option(option):
                case "use":
                    parts: list[str] = option.strip().split(maxsplit=1)

                    if (
                        len(parts) > 1
                        and re.fullmatch(PAYLOAD_IDENTIFIER_PATTERN, parts[1])
                        and (self.__directory / f"{parts[1]}.payload").is_file()
                    ):
                        payload: Path = fetch_payload_by_identifier(
                            self.__directory, parts[1]
                        )

                        self.prepare(payload)

                    elif (
                        len(parts) > 1
                        and parts[1].isdigit()
                        and 1 <= int(parts[1]) <= total_payloads
                    ):
                        payload: Path = fetch_payload_by_index(
                            self.__directory, int(parts[1])
                        )

                        self.prepare(payload)

                    else:
                        self._handle_invalid_input(
                            message=f"Please enter a payload number (1-{total_payloads}) or identifier."
                        )

                case "page":
                    parts: list[str] = option.strip().split(maxsplit=1)

                    if (
                        len(parts) > 1
                        and parts[1].isdigit()
                        and 1 <= int(parts[1]) <= len(payloads_by_page)
                    ):
                        current_page = int(parts[1])

                    else:
                        self._handle_invalid_input(
                            message=f"Please enter a page number between 1 and {total_pages}."
                        )

                case "help":
                    render_main_help()

                case "exit":
                    console.exit(
                        log_level=LogLevel.NOTICE, message=f"Signed out of {TOOL_NAME}."
                    )

                case _:
                    self._handle_invalid_input(message="Please enter a valid input.")

    @staticmethod
    def _normalize_option(option: str) -> str:
        """Normalize a user command by removing whitespace and converting it to lowercase.

        Args:
            option: Raw command entered by the user.

        Returns:
            Normalized command keyword.
        """
        normalized: str = option.strip().lower()
        return normalized.split(maxsplit=1)[0] if normalized else ""

    @staticmethod
    def _load_variables(placeholders: list[str]) -> dict[str, str | None]:
        """Initialize configuration variables for payload placeholders.

        Args:
            placeholders: List of placeholder names.

        Returns:
            Dictionary mapping placeholder names to None.
        """
        return {placeholder: None for placeholder in placeholders}

    @staticmethod
    def _validate_input(
        prompt: str, condition: Callable[[str], bool], failure_message: str
    ) -> str:
        """Request user input until the validation condition is satisfied.

        Args:
            prompt: Message displayed to the user.
            condition: Callable used to validate the input.
            failure_message: Warning displayed when validation fails.

        Returns:
            Validated user input.
        """
        while True:
            value: str = input(prompt).strip()

            if condition(value):
                return value

            console.log(
                log_level=LogLevel.WARNING,
                message=failure_message,
            )

    @staticmethod
    def _handle_invalid_input(message: str) -> None:
        """Display a warning for invalid user input.

        Args:
            message: Warning message to display.
        """
        console.log(
            log_level=LogLevel.WARNING,
            message=message,
        )

        time.sleep(1)
