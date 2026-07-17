"""
Domain model representing a mutual fund.
"""

from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class Fund(BaseModel):
    """
    Mutual Fund domain object.
    """

    model_config = ConfigDict(
        from_attributes=True,
        extra="ignore",
        populate_by_name=True,
    )

    scheme_code: int = Field(
        ...,
        description="Unique AMFI scheme code",
        examples=[118931],
    )

    scheme_name: str = Field(
        ...,
        description="Scheme name",
    )

    amc_name: Optional[str] = Field(
        default=None,
        description="Asset Management Company",
    )

    category: Optional[str] = Field(
        default=None,
        description="Fund category",
    )

    benchmark: Optional[str] = Field(
        default=None,
        description="Primary benchmark",
    )

    benchmark_2: Optional[str] = Field(
        default=None,
        description="Secondary benchmark",
    )

    fund_manager: Optional[str] = None

    inception_date: Optional[date] = None

    first_nav_date: Optional[date] = None

    last_nav_date: Optional[date] = None

    @property
    def is_index_fund(self) -> bool:
        """
        Returns True if the benchmark suggests an index fund.
        """
        if self.benchmark is None:
            return False

        text = self.benchmark.upper()

        return (
            "NIFTY" in text
            or "S&P" in text
            or "CRISIL" in text
        )

    @property
    def display_name(self) -> str:
        return self.scheme_name