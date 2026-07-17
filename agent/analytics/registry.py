"""
Registry for analytics metrics.
"""

from __future__ import annotations

from agent.analytics.metrics.base import BaseMetric
from agent.core.base_registry import BaseRegistry


class MetricRegistry(BaseRegistry[BaseMetric]):
    """
    Stores all registered analytics metrics.
    """

    def register(
        self,
        metric: BaseMetric,
    ) -> None:

        if self.exists(metric.name):
            raise ValueError(
                f"Metric '{metric.name}' already registered."
            )

        super().register(
            metric.name,
            metric,
        )

    def load(
        self,
        metrics: list[BaseMetric],
    ) -> None:

        for metric in metrics:
            self.register(metric)