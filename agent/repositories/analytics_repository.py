"""
Repository for fund analytics.
"""

from agent.repositories.base import BaseRepository


class AnalyticsRepository(BaseRepository):

    GET_BENCHMARK = """
    SELECT benchmark
    FROM schemes
    WHERE scheme_code = ?
    """

    def get_benchmark(
        self,
        scheme_code: int,
    ) -> str | None:

        df = self.query(
            self.GET_BENCHMARK,
            (
                scheme_code,
            ),
        )

        if df.empty:
            return None

        return df.iloc[0]["benchmark"]