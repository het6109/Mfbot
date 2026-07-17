from agent.repositories.fund_analytics_repository import FundAnalyticsRepository

repo = FundAnalyticsRepository()

analytics = repo.get(100033)

print(analytics)