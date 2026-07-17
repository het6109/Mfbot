"""
Represents the output of any tool.
"""

from typing import Any

from pydantic import BaseModel, Field


class ToolResult(BaseModel):

    tool: str = Field(
        description="Tool that produced the result."
    )

    success: bool = True

    message: str = ""

    data: Any = None

    metadata: dict = Field(
        default_factory=dict
    )