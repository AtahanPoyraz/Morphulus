"""Function decorators.

Provides reusable decorators for timing task execution and for
centralized exception handling across the application.
"""

import time
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

from config.constants import TOOL_NAME
from config.styles import LogLevel
from exception.errors import (
    DependencyNotFoundError,
    PayloadCompilationError,
    PayloadCreationError,
    PayloadNotFoundError,
    PayloadObfuscationError,
    RequirementsFileNotFoundError,
    UnsupportedLogLevelError,
)
from util import console

# Parameter specification and return type of the decorated callable,
# used to preserve its signature through the decorator.
Params = ParamSpec("Params")
ReturnType = TypeVar("ReturnType")


def task(func: Callable[Params, ReturnType]) -> Callable[Params, ReturnType]:
    """Measure and log the execution time of the wrapped function.

    The elapsed time is logged at ``DEBUG`` level even if the function
    raises, since the timing runs in a ``finally`` block.

    Args:
        func: The function to time.

    Returns:
        The wrapped function with identical signature.
    """

    @wraps(func)
    def wrapper(*args: Params.args, **kwargs: Params.kwargs) -> ReturnType:
        start_time: float = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            elapsed_time: float = time.perf_counter() - start_time

            console.log(
                log_level=LogLevel.DEBUG,
                message=f"Task '{func.__name__}' finished in {elapsed_time:.2f} seconds.",
            )

    return wrapper


def global_exception_handler(
    func: Callable[Params, ReturnType],
) -> Callable[Params, ReturnType]:
    """Catch known exceptions and terminate the program gracefully.

    Each known application error is translated into a final console
    message and a program exit. ``KeyboardInterrupt`` is treated as a
    clean sign-out. Any unforeseen exception is logged and re-raised so
    that the traceback is preserved.

    Args:
        func: The function to guard.

    Returns:
        The wrapped function with identical signature.
    """

    @wraps(func)
    def wrapper(*args: Params.args, **kwargs: Params.kwargs) -> ReturnType:
        try:
            return func(*args, **kwargs)

        except UnsupportedLogLevelError as e:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Unsupported log level in '{func.__name__}': {e}",
            )

        except DependencyNotFoundError as e:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Dependency not found in '{func.__name__}': {e}",
            )

        except RequirementsFileNotFoundError as e:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Requirements file not found in '{func.__name__}': {e}",
            )

        except PayloadNotFoundError as e:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Payload not found in '{func.__name__}': {e}",
            )

        except PayloadCreationError as e:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Payload creation failed in '{func.__name__}': {e}",
            )

        except PayloadObfuscationError as e:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Payload obfuscation failed in '{func.__name__}': {e}",
            )

        except PayloadCompilationError as e:
            console.exit(
                log_level=LogLevel.ERROR,
                message=f"Payload compilation failed in '{func.__name__}': {e}",
            )

        except KeyboardInterrupt:
            console.exit(
                log_level=LogLevel.NOTICE,
                message=f"Signed out of {TOOL_NAME}.",
            )

        except Exception as e:
            console.log(
                log_level=LogLevel.ERROR,
                message=f"An unexpected error occurred in '{func.__name__}': {e}",
            )
            raise

    return wrapper
