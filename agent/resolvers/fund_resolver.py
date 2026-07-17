"""
Resolve user fund names into the best matching scheme.
"""

from agent.repositories.fund_repository import FundRepository
from agent.resolvers.base import BaseResolver


class FundResolver(BaseResolver):

    def __init__(self):

        self.repository = FundRepository()

    # ---------------------------------------------------------

    def resolve(
        self,
        query: str,
    ):

        candidates = self.repository.search_candidates(
            query,
        )

        if not candidates:
            return None

        scored = sorted(
            candidates,
            key=self._score,
            reverse=True,
        )

        return scored[0]

    # ---------------------------------------------------------

    def _score(
        self,
        fund,
    ) -> int:
        """
        Score a fund based on business rules.
        Higher score = better candidate.
        """

        score = 0

        name = fund.scheme_name.upper()

        # Prefer Direct plans
        if "DIRECT" in name:
            score += 100

        # Prefer Growth over IDCW
        if "GROWTH" in name:
            score += 50

        if "IDCW" in name:
            score -= 25

        # Avoid Dividend terminology
        if "DIVIDEND" in name:
            score -= 50

        return score