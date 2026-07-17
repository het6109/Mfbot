"""
Rolling return statistics model.
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel


class RollingReturn(BaseModel):

    scheme_code: int

    rolling_period: str

    avg_return: float

    median_return: float

    best_return: float

    worst_return: float

    std_return: float

    positive_ratio: float

    observations: int

    updated_at: datetime