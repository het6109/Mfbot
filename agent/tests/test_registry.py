from agent.runtime.tool_registry import ToolRegistry

from agent.tools.search_fund_tool import SearchFundTool

registry = ToolRegistry()

registry.register(
    SearchFundTool()
)

print("=" * 80)

print("Registered Tools")

print("=" * 80)

print()

print(registry.names())

print()

tool = registry.get("search_fund")

print(tool)

print()

result = tool.execute(
    keyword="HDFC"
)

print(result[:3])