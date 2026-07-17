"""
Annualized volatility metric.
"""

from __future__ import annotations

import numpy as np

from agent.analytics.metrics.base import BaseMetric
from agent.analytics.models import AnalyticsContext


class AnnualVolatilityMetric(BaseMetric):

    name = "annual_volatility"

    def compute(
        self,
        context: AnalyticsContext,
        cache: dict,
    ) -> float | None:

        returns = context.input.returns

        if returns is None:
            return None

        returns = returns.dropna()

        if len(returns) < 2:
            return None

        return float(
            returns.std(ddof=1)
            * np.sqrt(252.0)
        )