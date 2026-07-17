"""
Utilities for aligning fund and benchmark return series.
"""

from __future__ import annotations

import pandas as pd


def align_returns(
    fund: pd.DataFrame,
    benchmark: pd.DataFrame,
) -> tuple[pd.Series, pd.Series]:

    merged = fund.merge(
        benchmark,
        left_on="nav_date",
        right_on="index_date",
        how="inner",
        suffixes=(
            "_fund",
            "_benchmark",
        ),
    )

    return (
        merged["daily_return_fund"],
        merged["daily_return_benchmark"],
    )