"""Shared type definitions used across the application."""

from typing import ParamSpec, TypeVar

# Parameter specification and return type for decorated callables.
CallableParams = ParamSpec("CallableParams")
CallableReturn = TypeVar("CallableReturn")

# General-purpose type variable.
GenericType = TypeVar("GenericType")
