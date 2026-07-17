"""
Base class for every AI tool.
"""

from abc import ABC, abstractmethod
from typing import Any


class BaseTool(ABC):
    """
    Base class for every AI tool.
    """

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @property
    @abstractmethod
    def description(self) -> str:
        ...

    @property
    def input_schema(self) -> dict:
        """
        JSON Schema describing tool arguments.

        Override in subclasses.
        """
        return {
            "type": "object",
            "properties": {},
            "required": [],
        }

    @abstractmethod
    def execute(self, **kwargs) -> Any:
        ...

    # ---------------------------------------------------------

    def definition(self) -> dict:
        """
        Return an OpenAI / Ollama compatible
        function definition.
        """

        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.input_schema,
            },
        }