"""
Standard result returned by every AI tool.
"""

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class ToolResult:
    """
    Standard wrapper around every tool execution.
    """

    success: bool

    payload: Any = None

    message: str = ""

    metadata: dict | None = None

    # ---------------------------------------------------------

    @classmethod
    def ok(
        cls,
        payload: Any,
        message: str = "",
        metadata: dict | None = None,
    ):

        return cls(
            success=True,
            payload=payload,
            message=message,
            metadata=metadata or {},
        )

    # ---------------------------------------------------------

    @classmethod
    def error(
        cls,
        message: str,
    ):

        return cls(
            success=False,
            payload=None,
            message=message,
            metadata={},
        )