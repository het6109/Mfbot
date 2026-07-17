"""
Analytics execution engine.
"""

from __future__ import annotations

from typing import Any

from agent.analytics.models import (
    AnalyticsContext,
    AnalyticsInput,
    AnalyticsResult,
)
from agent.analytics.registry import MetricRegistry


class AnalyticsEngine:
    """
    Executes all registered analytics metrics.
    """

    def __init__(
        self,
        registry: MetricRegistry,
    ) -> None:

        self._registry = registry

    def compute(
        self,
        analytics_input: AnalyticsInput,
    ) -> AnalyticsResult:

        context = AnalyticsContext(
            input=analytics_input,
        )

        cache: dict[str, Any] = {}

        for metric in self._registry.all():
            self._compute_metric(
                metric.name,
                context,
                cache,
            )

        return AnalyticsResult(
            metrics=cache,
        )

    def _compute_metric(
        self,
        metric_name: str,
        context: AnalyticsContext,
        cache: dict[str, Any],
    ) -> None:

        if metric_name in cache:
            return

        metric = self._registry.get(metric_name)

        if metric is None:
            raise ValueError(
                f"Unknown metric '{metric_name}'."
            )

        for dependency in metric.depends_on:
            self._compute_metric(
                dependency,
                context,
                cache,
            )

        cache[metric.name] = metric.compute(
            context,
            cache,
        )