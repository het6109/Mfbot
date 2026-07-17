"""
Category percentile computation.

Every metric is compared only against
funds belonging to the same category.
"""

from __future__ import annotations

import pandas as pd


class CategoryPercentileEngine:

    @staticmethod
    def percentile(
        df: pd.DataFrame,
        metric: str,
        ascending: bool,
    ) -> pd.Series:

        values = df[metric]

        pct = values.rank(
            pct=True,
            ascending=ascending,
            method="average",
        )

        return pct * 100.0

    @classmethod
    def compute(
        cls,
        df: pd.DataFrame,
    ) -> pd.DataFrame:

        result = df.copy()

        metric_config = {

            "annual_return": False,

            "annual_volatility": True,

            "max_drawdown": True,

            "sharpe_ratio": False,

            "sortino_ratio": False,

            "calmar_ratio": False,

            "annual_alpha": False,

            "tracking_error": True,

            "information_ratio": False,

            "expense_ratio_pct": True,

        }

        for metric, ascending in metric_config.items():

            if metric not in result.columns:
                continue

            result[f"{metric}_pct"] = cls.percentile(
                result,
                metric,
                ascending,
            )

        return result