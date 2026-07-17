"""
Runtime model representing a tool invocation.
"""

from pydantic import BaseModel, ConfigDict, Field


class ToolCall(BaseModel):
    """
    A planned tool execution.
    """

    model_config = ConfigDict(
        extra="forbid",
    )

    tool: str = Field(
        description="Name of the tool to execute.",
    )

    arguments: dict = Field(
        default_factory=dict,
        description="Arguments passed to the tool.",
    )