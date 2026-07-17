"""
Repository supplying data required by the scoring engine.
"""

from __future__ import annotations

from agent.models.fund_score_input import FundScoreInput
from agent.repositories.base import BaseRepository


class ScoringRepository(BaseRepository):

    QUERY = """
    SELECT

        fa.scheme_code,

        s.category,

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

    INNER JOIN schemes s
        ON fa.scheme_code = s.scheme_code

    LEFT JOIN fund_performance fp
        ON fa.scheme_code = fp.scheme_code

    LEFT JOIN fund_ratings fr
        ON fa.scheme_code = fr.scheme_code

    ORDER BY
        s.category,
        fa.scheme_code
    """

    def get_all(self) -> list[FundScoreInput]:

        return self.many(
            FundScoreInput,
            self.QUERY,
        )