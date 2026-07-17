"""
Business service responsible for comparing mutual funds.
"""

from agent.comparators.alpha import AlphaComparator
from agent.comparators.beta import BetaComparator
from agent.comparators.information_ratio import (
    InformationRatioComparator,
)
from agent.comparators.rating import RatingComparator
from agent.comparators.registry import ComparatorRegistry

from agent.models.fund_comparison import FundComparison
from agent.services.profile_service import ProfileService


class ComparisonService:
    """
    Business service responsible for deterministic
    comparison between two mutual funds.
    """

    def __init__(self):

        self.profile_service = ProfileService()

        self.registry = ComparatorRegistry()

        self._register_comparators()

    # ---------------------------------------------------------

    def compare(
        self,
        scheme_code_a: int,
        scheme_code_b: int,
    ) -> FundComparison:

        fund_a = self.profile_service.get_profile(
            scheme_code_a,
        )

        fund_b = self.profile_service.get_profile(
            scheme_code_b,
        )

        if fund_a is None:
            raise ValueError(
                f"Fund {scheme_code_a} not found."
            )

        if fund_b is None:
            raise ValueError(
                f"Fund {scheme_code_b} not found."
            )

        metrics = []

        for comparator in self.registry.get_all():

            metrics.append(
                comparator.compare(
                    fund_a,
                    fund_b,
                )
            )

        winner = self._overall_winner(
            metrics,
        )

        return FundComparison(
            fund_a=fund_a,
            fund_b=fund_b,
            comparison_type=self._comparison_type(
                fund_a,
                fund_b,
            ),
            metrics=metrics,
            summary=self._build_summary(
                fund_a,
                fund_b,
                metrics,
                winner,
            ),
            winner=winner,
        )

    # ---------------------------------------------------------

    def _register_comparators(self):

        self.registry.register(
            RatingComparator()
        )

        self.registry.register(
            AlphaComparator()
        )

        self.registry.register(
            InformationRatioComparator()
        )

        self.registry.register(
            BetaComparator()
        )

    # ---------------------------------------------------------

    def _comparison_type(
        self,
        fund_a,
        fund_b,
    ):

        active_a = (
            fund_a.information_ratio
            is not None
        )

        active_b = (
            fund_b.information_ratio
            is not None
        )

        if active_a and active_b:
            return "active"

        if not active_a and not active_b:
            return "passive"

        return "mixed"

    # ---------------------------------------------------------

    def _overall_winner(
        self,
        metrics,
    ):

        scores = {
            "fund_a": 0,
            "fund_b": 0,
        }

        for metric in metrics:

            if metric.winner in scores:

                scores[
                    metric.winner
                ] += 1

        if scores["fund_a"] > scores["fund_b"]:
            return "fund_a"

        if scores["fund_b"] > scores["fund_a"]:
            return "fund_b"

        return "tie"
    
        # ---------------------------------------------------------

    def _build_summary(
        self,
        fund_a,
        fund_b,
        metrics,
        winner,
    ) -> str:
        """
        Build a deterministic financial summary.
        """

        observations = []

        for metric in metrics:

            if metric.name == "Rating":

                if metric.winner == "tie":
                    observations.append(
                        "Both funds have identical peer ratings."
                    )

                elif metric.winner == "fund_a":
                    observations.append(
                        f"{fund_a.scheme_name} has a higher peer rating."
                    )

                elif metric.winner == "fund_b":
                    observations.append(
                        f"{fund_b.scheme_name} has a higher peer rating."
                    )

            elif metric.name == "Annual Alpha":

                if metric.winner == "fund_a":
                    observations.append(
                        f"{fund_a.scheme_name} has generated higher annual alpha, indicating stronger benchmark outperformance."
                    )

                elif metric.winner == "fund_b":
                    observations.append(
                        f"{fund_b.scheme_name} has generated higher annual alpha, indicating stronger benchmark outperformance."
                    )

            elif metric.name == "Information Ratio":

                if metric.winner == "fund_a":
                    observations.append(
                        f"{fund_a.scheme_name} exhibits better risk-adjusted returns through a higher Information Ratio."
                    )

                elif metric.winner == "fund_b":
                    observations.append(
                        f"{fund_b.scheme_name} exhibits better risk-adjusted returns through a higher Information Ratio."
                    )

            elif metric.name == "Beta":

                if metric.winner == "fund_a":
                    observations.append(
                        f"{fund_a.scheme_name} has lower market sensitivity based on Beta."
                    )

                elif metric.winner == "fund_b":
                    observations.append(
                        f"{fund_b.scheme_name} has lower market sensitivity based on Beta."
                    )

        observations.append("")

        if winner == "fund_a":

            observations.append(
                f"Overall, {fund_a.scheme_name} performs better across the available metrics."
            )

        elif winner == "fund_b":

            observations.append(
                f"Overall, {fund_b.scheme_name} performs better across the available metrics."
            )

        else:

            observations.append(
                "Overall, both funds perform similarly based on the available metrics."
            )

        return "\n".join(observations)