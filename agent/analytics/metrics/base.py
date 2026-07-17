"""
Base class for analytics metrics.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod
from typing import Any

from agent.analytics.models import AnalyticsContext


class BaseMetric(ABC):
    """
    Base interface implemented by every metric.
    """

    name: str

    depends_on: tuple[str, ...] = ()

    @abstractmethod
    def compute(
        self,
        context: AnalyticsContext,
        cache: dict[str, Any],
    ) -> Any:
        """
        Compute the metric.

        Parameters
        ----------
        context
            Analytics execution context.

        cache
            Previously computed metrics.

        Returns
        -------
        Any
            Computed metric value.
        """
        raise NotImplementedError