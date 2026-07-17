"""
Business service responsible for loading complete fund profiles.
"""

from agent.models.fund_profile import FundProfile
from agent.repositories.fund_profile_repository import (
    FundProfileRepository,
)
from agent.repositories.fund_repository import (
    FundRepository,
)


class ProfileService:
    """
    Service responsible for returning the best available
    profile for a mutual fund.
    """

    def __init__(self):

        self.profile_repository = FundProfileRepository()
        self.fund_repository = FundRepository()

    # ---------------------------------------------------------

    def get_profile(
        self,
        scheme_code: int,
    ) -> FundProfile | None:
        """
        Return the richest available profile.

        If the requested scheme has no analytics,
        automatically search equivalent schemes
        from the same fund family.
        """

        profile = self.profile_repository.get_profile(
            scheme_code,
        )

        if profile is None:
            return None

        if self._has_analytics(profile):
            return profile

        candidates = self.fund_repository.find_equivalent_schemes(
            scheme_code,
        )

        for candidate in candidates:

            candidate_profile = (
                self.profile_repository.get_profile(
                    candidate.scheme_code,
                )
            )

            if (
                candidate_profile is not None
                and self._has_analytics(candidate_profile)
            ):
                return candidate_profile

        return profile

    # ---------------------------------------------------------

    @staticmethod
    def _has_analytics(
        profile: FundProfile,
    ) -> bool:
        """
        Returns True if the profile contains
        usable analytics.
        """

        return any(
            value is not None
            for value in (
                profile.rating,
                profile.annual_alpha,
                profile.information_ratio,
                profile.beta,
            )
        )