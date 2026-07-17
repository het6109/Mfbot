"""
Build LLM context from tool results.
"""

from agent.ai.serializers.registry import (
    SerializerRegistry,
)
from agent.runtime.tool_result import ToolResult


class ContextBuilder:
    """
    Convert tool results into structured
    markdown context for the LLM.
    """

    def __init__(self):

        self.registry = SerializerRegistry()

    # -----------------------------------------------------

    def build(
        self,
        result: ToolResult,
    ) -> str:

        if not result.success:
            return result.message

        payload = result.payload

        serializer = self.registry.get_serializer(
            type(payload),
        )

        if serializer is None:
            return str(payload)

        return serializer.serialize(
            payload,
        )