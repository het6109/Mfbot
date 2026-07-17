from agent.repositories.return_repository import ReturnRepository

repo = ReturnRepository()

rows = repo.get_returns(
    100033,
)

print(len(rows))

print(rows[:5])