from pprint import pprint

from agent.tools.fund_tools import (
    search_fund,
    get_fund_profile,
)

funds = search_fund("HDFC")

pprint(funds)

print()

profile = get_fund_profile(
    funds[0]["scheme_code"]
)

pprint(profile)