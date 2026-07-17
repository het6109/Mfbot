"""
Repository for complete fund profiles.
"""

from agent.models.fund_profile import FundProfile
from agent.repositories.base import BaseRepository


class FundProfileRepository(BaseRepository):
    """
    Repository for loading a complete mutual fund profile.

    Aggregates information from:
        - schemes
        - fund_ratings
        - fund_performance
        - index_fund_performance
    """

    PROFILE_QUERY = """
    SELECT

        s.scheme_code,
        s.scheme_name,
        s.amc_name,
        s.category,

        s.benchmark,
        s.benchmark_2,

        s.fund_manager,

        s.inception_date,

        sc.expense_ratio_pct,

        sc.minimum_investment_inr,

        sc.exit_load_desc,

        fa.annual_return,

        fa.annual_volatility,

        fa.max_drawdown,

        fa.sharpe_ratio,

        fa.sortino_ratio,

        fa.calmar_ratio,

        fr.rating,

        fr.category AS rating_category,

        fr.n_peers AS peer_count,

        fp.beta,

        fp.ann_alpha AS annual_alpha,

        fp.ann_excess_ret AS annual_excess_return,

        fp.ann_excess_std AS tracking_error,

        fp.ir AS information_ratio

    FROM schemes s

    LEFT JOIN scheme_characteristics sc
        ON s.scheme_code = sc.scheme_code

    LEFT JOIN fund_analytics fa
        ON s.scheme_code = fa.scheme_code

    LEFT JOIN fund_ratings fr
        ON s.scheme_code = fr.scheme_code

    LEFT JOIN fund_performance fp
        ON s.scheme_code = fp.scheme_code

    WHERE s.scheme_code = ?
    """

    # ---------------------------------------------------------

    def get_profile(
        self,
        scheme_code: int,
    ) -> FundProfile | None:
        """
        Return the complete profile for a mutual fund.
        """

        return self.first(
            FundProfile,
            self.PROFILE_QUERY,
            (scheme_code,),
        )

    # ---------------------------------------------------------

