"""
Base class for all financial metric comparators.
"""

from abc import ABC, abstractmethod

from agent.models.fund_comparison import ComparisonMetric
from agent.models.fund_profile import FundProfile


class BaseComparator(ABC):
    """
    Base class for comparing a single financial metric.
    """

    name: str = ""

    @abstractmethod
    def compare(
        self,
        fund_a: FundProfile,
        fund_b: FundProfile,
    ) -> ComparisonMetric:
        """
        Compare a single metric between two funds.
        """
        raise NotImplementedError

    # ---------------------------------------------------------

    def higher_is_better(
        self,
        value_a,
        value_b,
    ):

        if value_a is None or value_b is None:
            return "unknown"

        if value_a > value_b:
            return "fund_a"

        if value_b > value_a:
            return "fund_b"

        return "tie"

    # ---------------------------------------------------------

    def lower_is_better(
        self,
        value_a,
        value_b,
    ):

        if value_a is None or value_b is None:
            return "unknown"

        if value_a < value_b:
            return "fund_a"

        if value_b < value_a:
            return "fund_b"

        return "tie"