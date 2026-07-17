"""
Calmar Ratio metric.
"""

from __future__ import annotations

from agent.analytics.metrics.base import BaseMetric
from agent.analytics.models import AnalyticsContext


class CalmarRatioMetric(BaseMetric):

    name = "calmar_ratio"

    depends_on = [
        "annual_return",
        "max_drawdown",
    ]

    def compute(
        self,
        context: AnalyticsContext,
        cache: dict,
    ) -> float | None:

        annual_return = cache["annual_return"]
        max_drawdown = cache["max_drawdown"]

        if annual_return is None:
            return None

        if max_drawdown is None:
            return None

        if max_drawdown <= 0:
            return None

        return annual_return / max_drawdown