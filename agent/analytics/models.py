"""
Analytics models.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    import pandas as pd


@dataclass(slots=True)
class AnalyticsInput:
    """
    Raw inputs required by the analytics engine.
    """

    # Primary fund
    nav: "pd.Series | None" = None
    returns: "pd.Series | None" = None

    # Benchmark
    benchmark_nav: "pd.Series | None" = None
    benchmark_returns: "pd.Series | None" = None

    # Configuration
    risk_free_rate: float = 0.065

    # Metadata
    years: float | None = None
    observations: int | None = None


@dataclass(slots=True)
class AnalyticsContext:
    """
    Context passed to every metric.
    """

    input: AnalyticsInput


@dataclass(slots=True)
class AnalyticsResult:
    """
    Output produced by AnalyticsEngine.
    """

    metrics: dict[str, Any] = field(default_factory=dict)