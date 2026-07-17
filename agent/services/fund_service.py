"""
Business service for mutual funds.
"""

from agent.core.logger import logger
from agent.repositories.fund_repository import FundRepository
from agent.repositories.fund_profile_repository import FundProfileRepository


class FundService:
    """
    Service layer.

    Contains business operations.
    Does NOT contain SQL.
    """

    def __init__(self):

        self.funds = FundRepository()
        self.profiles = FundProfileRepository()

    # ----------------------------------------------------

    def search(self, keyword: str):

        logger.info(f"Searching funds: {keyword}")

        return self.funds.search(keyword)

    # ----------------------------------------------------

    def get_profile(self, scheme_code: int):

        logger.info(f"Loading profile: {scheme_code}")

        return self.profiles.get(scheme_code)

    # ----------------------------------------------------

    def get_by_category(self, category: str):

        logger.info(f"Category search: {category}")

        return self.funds.get_by_category(category)

    # ----------------------------------------------------

    def get_by_amc(self, amc: str):

        logger.info(f"AMC search: {amc}")

        return self.funds.get_by_amc(amc)