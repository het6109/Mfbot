from agent.services.fund_service import FundService

service = FundService()

print("=" * 80)
print("SEARCH")
print("=" * 80)

funds = service.search("HDFC")

print(len(funds))

print()

print(funds[0])

print()

print("=" * 80)
print("PROFILE")
print("=" * 80)

profile = service.get_profile(funds[0].scheme_code)

print(profile)