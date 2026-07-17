"""
Category-wise z-score normalization.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


class ZScoreNormalizer:

    @staticmethod
    def normalize(
        df: pd.DataFrame,
        column: str,
        higher_is_better: bool = True,
    ) -> pd.Series:

        values = df[column].astype(float)

        mean = values.mean()

        std = values.std(ddof=0)

        if std == 0 or np.isnan(std):
            return pd.Series(
                np.zeros(len(df)),
                index=df.index,
            )

        z = (values - mean) / std

        if not higher_is_better:
            z *= -1

        return z.fillna(0.0)