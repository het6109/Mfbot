"""
Serializer for FundProfile.
"""

from agent.ai.serializers.base import BaseSerializer
from agent.models.fund_profile import FundProfile


class FundProfileSerializer(BaseSerializer):
    """
    Serialize a FundProfile into structured markdown
    for the LLM.
    """

    def serialize(
        self,
        profile: FundProfile,
    ) -> str:

        lines = []

        lines.append("# Mutual Fund Profile")
        lines.append("")

        lines.append("## Basic Information")
        lines.append("")
        lines.append(f"Scheme: {profile.scheme_name}")
        lines.append(f"AMC: {profile.amc_name}")
        lines.append(f"Category: {profile.category}")
        lines.append(f"Benchmark: {profile.benchmark}")

        if profile.benchmark_2:
            lines.append(f"Secondary Benchmark: {profile.benchmark_2}")

        lines.append("")

        lines.append("---")
        lines.append("")
        lines.append("## Performance Metrics")
        lines.append("")

        metrics = [
            ("Rating", profile.rating),
            ("Annual Alpha", profile.annual_alpha),
            ("Information Ratio", profile.information_ratio),
            ("Beta", profile.beta),
        ]

        for name, value in metrics:

            if value is None:
                lines.append(f"- {name}: Not Available")
            else:
                lines.append(f"- {name}: {value}")

        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("## Verified Observations")
        lines.append("")

        if profile.rating is not None:

            if profile.rating >= 4.5:
                lines.append(
                    "- The fund has an excellent peer rating."
                )

            elif profile.rating >= 3.5:
                lines.append(
                    "- The fund has an above-average peer rating."
                )

        if (
            profile.information_ratio is not None
            and profile.information_ratio > 2
        ):
            lines.append(
                "- Strong risk-adjusted performance."
            )

        if (
            profile.beta is not None
            and profile.beta < 1
        ):
            lines.append(
                "- Lower market sensitivity than the benchmark."
            )

        if (
            profile.annual_alpha is not None
            and profile.annual_alpha > 0
        ):
            lines.append(
                "- Positive benchmark outperformance."
            )

        lines.append("")
        lines.append("---")
        lines.append("")
        lines.append("## Instructions")
        lines.append("")
        lines.append(
            "The above information is deterministic."
        )
        lines.append(
            "Do not invent statistics."
        )
        lines.append(
            "Use the verified observations while writing the report."
        )

        return "\n".join(lines)