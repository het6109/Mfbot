"""
LLM tools for fund operations.
"""

from agent.services.fund_service import FundService

service = FundService()


def search_fund(keyword: str):
    """
    Search mutual funds.
    """

    funds = service.search(keyword)

    return [
        {
            "scheme_code": f.scheme_code,
            "scheme_name": f.scheme_name,
            "amc": f.amc_name,
            "category": f.category,
        }
        for f in funds
    ]


def get_fund_profile(scheme_code: int):
    """
    Get complete profile of a fund.
    """

    profile = service.get_profile(scheme_code)

    if profile is None:
        return None

    return profile.model_dump()