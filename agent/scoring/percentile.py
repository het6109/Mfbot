"""
Percentile ranking.
"""

from __future__ import annotations

import pandas as pd


class PercentileRanker:

    @staticmethod
    def rank(
        scores: pd.Series,
    ) -> pd.Series:

        return (
            scores.rank(
                pct=True,
                method="average",
            )
            * 100.0
        )