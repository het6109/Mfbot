"""
Annualized geometric return metric.
"""

from __future__ import annotations

import numpy as np

from agent.analytics.metrics.base import BaseMetric
from agent.analytics.models import AnalyticsContext


class AnnualReturnMetric(BaseMetric):

    name = "annual_return"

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

        cumulative = np.prod(
            1.0 + returns.to_numpy(dtype=float)
        )

        return float(
            cumulative ** (252.0 / len(returns))
            - 1.0
        )