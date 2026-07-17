"""
Rolling return calculator.
"""

from __future__ import annotations

from datetime import datetime

import numpy as np
import pandas as pd

from agent.models.rolling_return import RollingReturn


class RollingReturnCalculator:

    @staticmethod
    def calculate(
        scheme_code: int,
        nav_history: pd.DataFrame,
        window_days: int,
        label: str,
    ) -> RollingReturn | None:

        nav_history = (
            nav_history
            .sort_values("nav_date")
            .dropna(subset=["nav"])
            .reset_index(drop=True)
        )

        if len(nav_history) <= window_days:
            return None

        navs = nav_history["nav"].to_numpy(dtype=float)

        values = []

        for i in range(len(navs) - window_days):

            start_nav = navs[i]
            end_nav = navs[i + window_days]

            if start_nav <= 0:
                continue

            values.append(
                (end_nav / start_nav) - 1.0
            )

        if not values:
            return None

        values = np.asarray(values, dtype=float)

        observations = len(values)

        std_return = (
            float(values.std(ddof=1))
            if observations > 1
            else 0.0
        )

        return RollingReturn(

            scheme_code=scheme_code,

            rolling_period=label,

            avg_return=float(values.mean()),

            median_return=float(np.median(values)),

            best_return=float(values.max()),

            worst_return=float(values.min()),

            std_return=std_return,

            positive_ratio=float(np.mean(values > 0)),

            observations=observations,

            updated_at=datetime.utcnow(),

        )