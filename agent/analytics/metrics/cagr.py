"""
Compound Annual Growth Rate (CAGR).
"""

from __future__ import annotations

from agent.analytics.metrics.base import BaseMetric
from agent.analytics.models import AnalyticsContext


class CAGRMetric(BaseMetric):

    name = "cagr"

    def compute(
        self,
        context: AnalyticsContext,
        cache: dict,
    ) -> float | None:

        nav = context.input.nav

        if nav is None:
            return None

        nav = nav.dropna()

        if len(nav) < 2:
            return None

        start = float(nav.iloc[0])
        end = float(nav.iloc[-1])

        if start <= 0:
            return None

        years = context.input.years

        if years is None or years <= 0:
            return None

        return float(
            (end / start) ** (1.0 / years) - 1.0
        )