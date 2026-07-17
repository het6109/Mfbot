"""
Repository for benchmark daily returns.
"""

from agent.models.benchmark_return import BenchmarkReturn
from agent.repositories.base import BaseRepository


class BenchmarkRepository(BaseRepository):

    GET_RETURNS = """
    SELECT
        index_name,
        index_date,
        daily_return
    FROM benchmark_daily_returns
    WHERE index_name = ?
    ORDER BY index_date
    """

    def get_returns(
        self,
        benchmark_name: str,
    ) -> list[BenchmarkReturn]:

        return self.many(
            BenchmarkReturn,
            self.GET_RETURNS,
            (
                benchmark_name,
            ),
        )