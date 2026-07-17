"""
Base resolver interface.
"""

from abc import ABC, abstractmethod


class BaseResolver(ABC):
    """
    Base class for all entity resolvers.
    """

    @abstractmethod
    def resolve(self, query: str):
        """
        Resolve user text into a domain object.
        """
        raise NotImplementedError