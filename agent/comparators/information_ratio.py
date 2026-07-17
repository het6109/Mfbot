"""
Comparator for information ratio.
"""

from agent.comparators.base import BaseComparator
from agent.models.fund_comparison import ComparisonMetric
from agent.models.fund_profile import FundProfile


class InformationRatioComparator(BaseComparator):

    name = "Information Ratio"

    def compare(
        self,
        fund_a: FundProfile,
        fund_b: FundProfile,
    ) -> ComparisonMetric:

        return ComparisonMetric(
            name=self.name,
            fund_a_value=fund_a.information_ratio,
            fund_b_value=fund_b.information_ratio,
            winner=self.higher_is_better(
                fund_a.information_ratio,
                fund_b.information_ratio,
            ),
        )