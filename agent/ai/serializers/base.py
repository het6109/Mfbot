"""
Base serializer for converting domain models into LLM context.
"""

from abc import ABC, abstractmethod


class BaseSerializer(ABC):
    """
    Every serializer converts one domain model
    into LLM-friendly markdown.
    """

    @abstractmethod
    def serialize(self, obj) -> str:
        """
        Convert an object into markdown context.
        """
        raise NotImplementedError