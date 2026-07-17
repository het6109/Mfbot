from agent.repositories.scoring_repository import (
    ScoringRepository,
)

from agent.scoring.scorer import (
    WeightedScorer,
)

from agent.scoring.percentile import (
    PercentileRanker,
)

import pandas as pd


repo = ScoringRepository()

rows = repo.get_all()

df = pd.DataFrame(
    [
        r.model_dump()
        for r in rows
    ]
)

category = df["category"].iloc[0]

subset = (
    df[df["category"] == category]
    .copy()
)

scorer = WeightedScorer(
    "agent/scoring/config/equity.json"
)

subset = scorer.score_category(
    subset
)

subset["percentile"] = (
    PercentileRanker.rank(
        subset["score"]
    )
)

print(
    subset[
        [
            "scheme_code",
            "score",
            "percentile",
        ]
    ]
    .sort_values(
        "score",
        ascending=False,
    )
    .head(20)
)