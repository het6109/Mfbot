"""
Recommendation rule engine.
"""

from __future__ import annotations

from agent.models.fund_profile import FundProfile


class RuleEngine:

    @staticmethod
    def manager_skill(
        fund: FundProfile,
    ) -> str:

        rating = fund.rating or 0.0

        if rating >= 4.5:
            return "Excellent"

        if rating >= 3.5:
            return "Good"

        if rating >= 2.5:
            return "Average"

        return "Weak"

    @staticmethod
    def portfolio_quality(
        fund: FundProfile,
    ) -> str:

        score = 0

        if (fund.sharpe_ratio or -999) > 1:
            score += 1

        if (fund.sortino_ratio or -999) > 1:
            score += 1

        if (fund.calmar_ratio or -999) > 1:
            score += 1

        if (fund.max_drawdown or 999) < 0.10:
            score += 1

        if score == 4:
            return "Excellent"

        if score >= 3:
            return "Good"

        if score >= 2:
            return "Average"

        return "Weak"

    @staticmethod
    def cost_efficiency(
        fund: FundProfile,
    ) -> str:

        expense = fund.expense_ratio_pct

        if expense is None:
            return "Unknown"

        if expense <= 1:
            return "Excellent"

        if expense <= 2:
            return "Good"

        return "Expensive"

    @staticmethod
    def consistency(
        fund: FundProfile,
    ) -> str:

        if fund.sortino_ratio is None:
            return "Unknown"

        if fund.sortino_ratio > 2:
            return "Excellent"

        if fund.sortino_ratio > 1:
            return "Good"

        if fund.sortino_ratio > 0:
            return "Average"

        return "Weak"