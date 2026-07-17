from pprint import pprint

from agent.tools.search_fund_tool import SearchFundTool

tool = SearchFundTool()

print("=" * 80)
print(tool.name)
print("=" * 80)

print(tool.description)

print()

print(tool.input_schema)

print()

result = tool.execute(
    keyword="HDFC"
)

print()

pprint(result[:5])