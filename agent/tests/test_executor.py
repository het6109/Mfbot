from pprint import pprint

from agent.runtime.executor import ToolExecutor
from agent.runtime.tool_registry import ToolRegistry

from agent.tools.search_fund_tool import SearchFundTool

registry = ToolRegistry()

registry.register(
    SearchFundTool()
)

executor = ToolExecutor(registry)

result = executor.execute(
    "search_fund",
    keyword="HDFC"
)

pprint(result[:5])