"""
LLM-based planner.
Uses Ollama native tool calling.
"""

from ollama import chat

from agent.runtime.models.tool_call import ToolCall
from agent.runtime.tool_registry import ToolRegistry


class Planner:

    def __init__(self, registry: ToolRegistry):

        self.registry = registry

    # ---------------------------------------------------------

    def plan(self, question: str) -> ToolCall | None:
        """
        Ask the model which tool should be used.
        """

        response = chat(
            model="qwen2.5:3b",
            messages=[
                {
                    "role": "user",
                    "content": question,
                }
            ],
            tools=self.registry.definitions(),
        )

        message = response.message

        if not message.tool_calls:
            return None

        call = message.tool_calls[0]

        return ToolCall(
            tool=call.function.name,
            arguments=call.function.arguments,
        )