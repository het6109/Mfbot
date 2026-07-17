"""
Sortino Ratio metric.
"""

from __future__ import annotations

import numpy as np

from agent.analytics.metrics.base import BaseMetric
from agent.analytics.models import AnalyticsContext


class SortinoRatioMetric(BaseMetric):

    name = "sortino_ratio"

    depends_on = [
        "annual_return",
    ]

    def compute(
        self,
        context: AnalyticsContext,
        cache: dict,
    ) -> float | None:

        returns = context.input.returns

        if returns is None:
            return None

        returns = returns.dropna()

        if returns.empty:
            return None

        downside = returns[returns < 0]

        if downside.empty:
            return None

        downside_deviation = (
            downside.std(ddof=1)
            * np.sqrt(252.0)
        )

        if downside_deviation <= 0:
            return None

        annual_return = cache["annual_return"]

        return (
            annual_return
            - context.input.risk_free_rate
        ) / downside_deviation