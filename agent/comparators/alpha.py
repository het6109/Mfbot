"""
Comparator for annual alpha.
"""

from agent.comparators.base import BaseComparator
from agent.models.fund_comparison import ComparisonMetric
from agent.models.fund_profile import FundProfile


class AlphaComparator(BaseComparator):

    name = "Annual Alpha"

    def compare(
        self,
        fund_a: FundProfile,
        fund_b: FundProfile,
    ) -> ComparisonMetric:

        return ComparisonMetric(
            name=self.name,
            fund_a_value=fund_a.annual_alpha,
            fund_b_value=fund_b.annual_alpha,
            winner=self.higher_is_better(
                fund_a.annual_alpha,
                fund_b.annual_alpha,
            ),
        )