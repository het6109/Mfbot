"""
Weighted category scoring engine.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from agent.scoring.normalizer import ZScoreNormalizer


class WeightedScorer:

    def __init__(
        self,
        weight_file: str,
    ):

        self.weights = json.loads(
            Path(weight_file).read_text()
        )

    def score_category(
        self,
        df: pd.DataFrame,
    ) -> pd.DataFrame:

        result = df.copy()

        result["score"] = 0.0

        lower_is_better = {
            "annual_volatility",
            "tracking_error",
            "max_drawdown",
            "beta",
        }

        for metric, weight in self.weights.items():

            if metric not in result.columns:
                continue

            z = ZScoreNormalizer.normalize(
                result,
                metric,
                higher_is_better=metric not in lower_is_better,
            )

            result[f"{metric}_z"] = z

            result["score"] += (
                z * weight
            )

        return result