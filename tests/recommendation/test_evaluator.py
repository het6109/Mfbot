from agent.repositories.fund_profile_repository import (
    FundProfileRepository,
)

from agent.recommendation.evaluator import (
    FundEvaluator,
)

repo = FundProfileRepository()

fund = repo.get_profile(100033)

evaluation = FundEvaluator.evaluate(fund)

print()

print("Scheme :", fund.scheme_name)

print()

print(evaluation.model_dump())