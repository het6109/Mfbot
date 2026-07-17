"""
Comparator for mutual fund ratings.
"""

from agent.comparators.base import BaseComparator
from agent.models.fund_comparison import ComparisonMetric
from agent.models.fund_profile import FundProfile


class RatingComparator(BaseComparator):

    name = "Rating"

    def compare(
        self,
        fund_a: FundProfile,
        fund_b: FundProfile,
    ) -> ComparisonMetric:

        return ComparisonMetric(
            name=self.name,
            fund_a_value=fund_a.rating,
            fund_b_value=fund_b.rating,
            winner=self.higher_is_better(
                fund_a.rating,
                fund_b.rating,
            ),
        )