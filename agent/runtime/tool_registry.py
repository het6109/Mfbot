"""
Registry for AI tools.
"""

from agent.core.base_registry import BaseRegistry
from agent.runtime.base_tool import BaseTool


class ToolRegistry(BaseRegistry[BaseTool]):
    """
    Registry responsible for managing all AI tools.
    """

    # ---------------------------------------------------------

    def register(
        self,
        tool: BaseTool,
    ) -> None:

        if self.exists(tool.name):
            raise ValueError(
                f"{tool.name} already registered."
            )

        super().register(
            tool.name,
            tool,
        )

    # ---------------------------------------------------------

    def definitions(
        self,
    ) -> list[dict]:
        """
        Return all tool definitions in
        OpenAI / Ollama function format.
        """

        return [
            tool.definition()
            for tool in self.all()
        ]

    # ---------------------------------------------------------

    def load(
        self,
        tools: list[BaseTool],
    ) -> None:
        """
        Register multiple tools.
        """

        for tool in tools:
            self.register(tool)