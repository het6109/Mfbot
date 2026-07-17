"""
Serializer for FundComparison.
"""

from agent.ai.serializers.base import BaseSerializer
from agent.models.fund_comparison import FundComparison


class FundComparisonSerializer(BaseSerializer):
    """
    Serializes a FundComparison into a structured markdown report
    suitable for an LLM.
    """

    def serialize(
        self,
        comparison: FundComparison,
    ) -> str:

        lines = []

        # ==========================================================
        # Header
        # ==========================================================

        lines.append("# Mutual Fund Comparison Report")
        lines.append("")

        lines.append("## Funds Compared")
        lines.append("")
        lines.append(f"**Fund A:** {comparison.fund_a.scheme_name}")
        lines.append(f"**Fund B:** {comparison.fund_b.scheme_name}")
        lines.append("")

        lines.append(f"**Comparison Type:** {comparison.comparison_type.title()}")
        lines.append("")

        # ==========================================================
        # Executive Summary
        # ==========================================================

        lines.append("---")
        lines.append("")
        lines.append("## Executive Summary")
        lines.append("")
        lines.append(comparison.summary)
        lines.append("")

        # ==========================================================
        # Metrics Table
        # ==========================================================

        lines.append("---")
        lines.append("")
        lines.append("## Comparison Table")
        lines.append("")

        lines.append("| Metric | Fund A | Fund B | Better |")
        lines.append("|--------|--------|--------|--------|")

        for metric in comparison.metrics:

            winner = {
                "fund_a": "Fund A",
                "fund_b": "Fund B",
                "tie": "Tie",
                "unknown": "-",
            }.get(metric.winner, "-")

            left = (
                f"{metric.fund_a_value:.3f}"
                if isinstance(metric.fund_a_value, (int, float))
                else "-"
            )

            right = (
                f"{metric.fund_b_value:.3f}"
                if isinstance(metric.fund_b_value, (int, float))
                else "-"
            )

            if metric.name == "Rating":

                left = (
                    f"{metric.fund_a_value:.1f} ⭐"
                    if metric.fund_a_value is not None
                    else "-"
                )

                right = (
                    f"{metric.fund_b_value:.1f} ⭐"
                    if metric.fund_b_value is not None
                    else "-"
                )

            lines.append(
                f"| {metric.name} | {left} | {right} | {winner} |"
            )

        lines.append("")

        # ==========================================================
        # Winner
        # ==========================================================

        lines.append("---")
        lines.append("")
        lines.append("## Overall Winner")
        lines.append("")

        if comparison.winner == "fund_a":

            lines.append(
                f"**{comparison.fund_a.scheme_name}**"
            )

        elif comparison.winner == "fund_b":

            lines.append(
                f"**{comparison.fund_b.scheme_name}**"
            )

        else:

            lines.append(
                "**Tie**"
            )

        lines.append("")

        # ==========================================================
        # Verified Facts
        # ==========================================================

        lines.append("---")
        lines.append("")
        lines.append("## Verified Facts")
        lines.append("")
        lines.append("- The metrics above are computed directly from the analytics database.")
        lines.append("- Numerical values are deterministic.")
        lines.append("- Do not modify any metric values.")
        lines.append("- Do not invent additional financial statistics.")
        lines.append("")

        return "\n".join(lines)