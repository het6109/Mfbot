"""
Unified analytics repository.
"""

from agent.models.fund_analytics import FundAnalytics
from agent.repositories.base import BaseRepository


class FundAnalyticsRepository(BaseRepository):

    QUERY = """
    SELECT

        fa.scheme_code,

        fa.annual_return,
        fa.annual_volatility,
        fa.max_drawdown,

        fa.sharpe_ratio,
        fa.sortino_ratio,
        fa.calmar_ratio,

        fp.beta,
        fp.ann_alpha AS annual_alpha,
        fp.ir AS information_ratio,
        fp.ann_excess_std AS tracking_error,

        fr.rating

    FROM fund_analytics fa

    LEFT JOIN fund_performance fp
        ON fa.scheme_code = fp.scheme_code

    LEFT JOIN fund_ratings fr
        ON fa.scheme_code = fr.scheme_code

    WHERE fa.scheme_code = ?
    """

    def get(
        self,
        scheme_code: int,
    ) -> FundAnalytics | None:

        return self.first(
            FundAnalytics,
            self.QUERY,
            (scheme_code,),
        )