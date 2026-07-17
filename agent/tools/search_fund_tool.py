"""
Search Fund Tool.
"""

from agent.runtime.base_tool import BaseTool
from agent.runtime.tool_result import ToolResult
from agent.services.fund_service import FundService


class SearchFundTool(BaseTool):
    """
    Search mutual funds by scheme name or AMC.
    """

    name = "search_fund"

    description = (
        "Search mutual funds by scheme name or AMC."
    )

    @property
    def input_schema(self) -> dict:

        return {
            "type": "object",
            "properties": {
                "keyword": {
                    "type": "string",
                    "description": (
                        "Fund name or AMC name."
                    ),
                }
            },
            "required": ["keyword"],
        }

    def __init__(self):

        self.service = FundService()

    # ---------------------------------------------------------

    def execute(
        self,
        keyword: str,
    ) -> ToolResult:

        funds = self.service.search(
            keyword,
        )

        data = [
            {
                "scheme_code": fund.scheme_code,
                "scheme_name": fund.scheme_name,
                "amc_name": fund.amc_name,
                "category": fund.category,
            }
            for fund in funds
        ]

        return ToolResult.ok(
            payload=data,
            message=f"{len(data)} matching funds found.",
            metadata={
                "count": len(data),
            },
        )