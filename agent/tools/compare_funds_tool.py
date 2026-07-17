"""
Tool for comparing two mutual funds.
"""

from agent.services.comparison_service import ComparisonService
from agent.runtime.base_tool import BaseTool
from agent.runtime.tool_result import ToolResult
from agent.resolvers.fund_resolver import FundResolver


class CompareFundsTool(BaseTool):
    """
    AI Tool for comparing two mutual funds.
    """

    name = "compare_funds"

    description = (
        "Compare two mutual funds using "
        "ratings and performance metrics."
    )

    @property
    def input_schema(self):

        return {
            "type": "object",
            "properties": {
                "fund_a": {
                    "type": "string",
                    "description": "First mutual fund.",
                },
                "fund_b": {
                    "type": "string",
                    "description": "Second mutual fund.",
                },
            },
            "required": [
                "fund_a",
                "fund_b",
            ],
        }

    def __init__(self):

        self.resolver = FundResolver()

        self.service = ComparisonService()

    # ---------------------------------------------------------

    def execute(
        self,
        fund_a: str,
        fund_b: str,
    ) -> ToolResult:

        left = self.resolver.resolve(
            fund_a,
        )

        right = self.resolver.resolve(
            fund_b,
        )

        if left is None:

            return ToolResult.error(
                f"Unable to find fund: {fund_a}"
            )

        if right is None:

            return ToolResult.error(
                f"Unable to find fund: {fund_b}"
            )

        comparison = self.service.compare(
            left.scheme_code,
            right.scheme_code,
        )

        return ToolResult.ok(
            comparison
        )