"""
Unified fund profile returned to higher layers.
"""

from __future__ import annotations

from datetime import date
from typing import Optional

from pydantic import BaseModel


class FundProfile(BaseModel):

    # --------------------------------------------------
    # Basic Information
    # --------------------------------------------------

    scheme_code: int

    scheme_name: str

    amc_name: Optional[str] = None

    category: Optional[str] = None

    benchmark: Optional[str] = None

    benchmark_2: Optional[str] = None

    fund_manager: Optional[str] = None

    inception_date: Optional[date] = None

    # --------------------------------------------------
    # Characteristics
    # --------------------------------------------------

    expense_ratio_pct: Optional[float] = None

    minimum_investment_inr: Optional[float] = None

    exit_load_desc: Optional[str] = None

    # --------------------------------------------------
    # Analytics
    # --------------------------------------------------

    annual_return: Optional[float] = None

    annual_volatility: Optional[float] = None

    max_drawdown: Optional[float] = None

    sharpe_ratio: Optional[float] = None

    sortino_ratio: Optional[float] = None

    calmar_ratio: Optional[float] = None

    # --------------------------------------------------
    # Performance
    # --------------------------------------------------

    beta: Optional[float] = None

    annual_alpha: Optional[float] = None

    annual_excess_return: Optional[float] = None

    tracking_error: Optional[float] = None

    information_ratio: Optional[float] = None

    # --------------------------------------------------
    # Rating
    # --------------------------------------------------

    rating: Optional[float] = None

    rating_category: Optional[str] = None

    peer_count: Optional[int] = None