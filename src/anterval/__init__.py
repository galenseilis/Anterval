"""Abstract intervals for arbitrary ordered types."""

from __future__ import annotations

from typing import Final

from .bounds import brunk_boyd_hawkins
from .core import Interval

__all__: Final[list[str]] = ["Interval", "brunk_boyd_hawkins"]
