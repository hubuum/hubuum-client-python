"""Pydantic's omission sentinel moved to the public namespace in 2.14."""

try:
    from pydantic import MISSING
except ImportError:  # Pydantic 2.12 and 2.13
    from pydantic.experimental.missing_sentinel import MISSING

__all__ = ["MISSING"]
