"""
Sharpe Ratio metric.
"""

from __future__ import annotations

from agent.analytics.metrics.base import BaseMetric
from agent.analytics.models import AnalyticsContext


class SharpeRatioMetric(BaseMetric):

    name = "sharpe_ratio"

    depends_on = [
        "annual_return",
        "annual_volatility",
    ]

    def compute(
        self,
        context: AnalyticsContext,
        cache: dict,
    ) -> float | None:

        annual_return = cache["annual_return"]
        annual_volatility = cache["annual_volatility"]

        if annual_return is None:
            return None

        if annual_volatility is None:
            return None

        if annual_volatility <= 0:
            return None

        return (
            annual_return
            - context.input.risk_free_rate
        ) / annual_volatility