from agent.repositories.benchmark_repository import BenchmarkRepository

repo = BenchmarkRepository()

rows = repo.get_returns(
    "NIFTY 50 TRI",
)

print("Rows :", len(rows))

print(rows[:5])