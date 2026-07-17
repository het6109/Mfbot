"""
Repository for daily returns.
"""

from __future__ import annotations

from pydantic import BaseModel

from agent.repositories.base import BaseRepository


class DailyReturn(BaseModel):

    scheme_code: int
    nav_date: str
    daily_return: float


class ReturnRepository(BaseRepository):

    QUERY = """
    SELECT

        scheme_code,
        nav_date,
        daily_return

    FROM mf_daily_returns

    WHERE scheme_code = ?

    ORDER BY nav_date
    """

    def get_returns(
        self,
        scheme_code: int,
    ) -> list[DailyReturn]:

        return self.many(
            DailyReturn,
            self.QUERY,
            (
                scheme_code,
            ),
        )