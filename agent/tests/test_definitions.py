from pprint import pprint

from agent.runtime.tool_registry import ToolRegistry
from agent.tools.search_fund_tool import SearchFundTool

registry = ToolRegistry()

registry.register(
    SearchFundTool()
)

pprint(
    registry.definitions()
)