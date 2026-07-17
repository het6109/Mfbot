"""
Profile Fund Tool.
"""

from agent.runtime.base_tool import BaseTool
from agent.runtime.tool_result import ToolResult
from agent.services.profile_service import ProfileService
from agent.repositories.fund_repository import FundRepository


class ProfileFundTool(BaseTool):
    """
    Retrieve the complete profile of a mutual fund.
    """

    name = "profile_fund"

    description = (
        "Retrieve the complete profile of a mutual fund."
    )

    @property
    def input_schema(self) -> dict:

        return {
            "type": "object",
            "properties": {
                "fund_name": {
                    "type": "string",
                    "description": (
                        "Name of the mutual fund."
                    ),
                }
            },
            "required": ["fund_name"],
        }

    def __init__(self):

        self.funds = FundRepository()

        self.service = ProfileService()

    # ---------------------------------------------------------

    def execute(
        self,
        fund_name: str,
    ) -> ToolResult:

        fund = self.funds.find_best_match(
            fund_name,
        )

        if fund is None:

            return ToolResult.error(
                f"Unable to find fund '{fund_name}'."
            )

        profile = self.service.get_profile(
            fund.scheme_code,
        )

        if profile is None:

            return ToolResult.error(
                "Profile unavailable."
            )

        return ToolResult.ok(
            payload=profile,
            message="Fund profile loaded.",
            metadata={
                "scheme_code": profile.scheme_code,
            },
        )