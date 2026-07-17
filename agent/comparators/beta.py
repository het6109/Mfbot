"""
Comparator for beta.
"""

from agent.comparators.base import BaseComparator
from agent.models.fund_comparison import ComparisonMetric
from agent.models.fund_profile import FundProfile


class BetaComparator(BaseComparator):

    name = "Beta"

    def compare(
        self,
        fund_a: FundProfile,
        fund_b: FundProfile,
    ) -> ComparisonMetric:

        return ComparisonMetric(
            name=self.name,
            fund_a_value=fund_a.beta,
            fund_b_value=fund_b.beta,
            winner=self.lower_is_better(
                fund_a.beta,
                fund_b.beta,
            ),
        )