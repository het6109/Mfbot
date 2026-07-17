from agent.repositories.scoring_repository import ScoringRepository

repo = ScoringRepository()

rows = repo.get_all()

print(len(rows))

print(rows[0])