"""
Fund evaluation orchestrator.

The evaluator delegates all decision making to the RuleEngine
and only assembles the final recommendation.
"""

from __future__ import annotations

from agent.models.fund_profile import FundProfile
from agent.recommendation.models import FundEvaluation
from agent.recommendation.rule_engine import RuleEngine


class FundEvaluator:

    @staticmethod
    def evaluate(
        fund: FundProfile,
    ) -> FundEvaluation:

        manager_skill = RuleEngine.manager_skill(
            fund,
        )

        portfolio_quality = RuleEngine.portfolio_quality(
            fund,
        )

        cost_efficiency = RuleEngine.cost_efficiency(
            fund,
        )

        consistency = RuleEngine.consistency(
            fund,
        )

        labels = [
            manager_skill,
            portfolio_quality,
            consistency,
        ]

        excellent_count = labels.count("Excellent")
        good_count = labels.count("Good")

        if excellent_count >= 2:
            overall = "Highly Recommended"

        elif excellent_count + good_count >= 2:
            overall = "Recommended"

        elif "Weak" in labels:
            overall = "Needs Review"

        else:
            overall = "Consider"

        explanation = (
            f"Manager Skill: {manager_skill}. "
            f"Portfolio Quality: {portfolio_quality}. "
            f"Consistency: {consistency}. "
            f"Cost Efficiency: {cost_efficiency}."
        )

        return FundEvaluation(

            scheme_code=fund.scheme_code,

            manager_skill=manager_skill,

            portfolio_quality=portfolio_quality,

            cost_efficiency=cost_efficiency,

            consistency=consistency,

            overall=overall,

            explanation=explanation,

        )