"""
Maximum Drawdown metric.
"""

from __future__ import annotations

import numpy as np

from agent.analytics.metrics.base import BaseMetric
from agent.analytics.models import AnalyticsContext


class MaxDrawdownMetric(BaseMetric):

    name = "max_drawdown"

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

        wealth = np.cumprod(
            1.0 + returns.to_numpy(dtype=float)
        )

        running_peak = np.maximum.accumulate(
            wealth
        )

        drawdown = (
            wealth - running_peak
        ) / running_peak

        return float(
            abs(drawdown.min())
        )