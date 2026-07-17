"""
Tool execution engine.
"""

from typing import Any

from agent.runtime.tool_registry import ToolRegistry


class ToolExecutor:
    """
    Executes tools from the registry.
    """

    def __init__(self, registry: ToolRegistry):

        self.registry = registry

    # ---------------------------------------------------------

    def execute(
        self,
        tool_name: str,
        **kwargs,
    ) -> Any:

        tool = self.registry.get(tool_name)

        if tool is None:

            raise ValueError(
                f"Unknown tool '{tool_name}'"
            )

        return tool.execute(**kwargs)