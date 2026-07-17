from agent.repositories.scoring_repository import (
    ScoringRepository,
)

from agent.percentile.category_percentile import (
    CategoryPercentileEngine,
)

from agent.recommendation.ranker import (
    RecommendationRanker,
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

category = "Equity Scheme - Large & Mid Cap Fund"

subset = df[
    df.category == category
].copy()

subset = (
    CategoryPercentileEngine.compute(
        subset,
    )
)

subset = (
    RecommendationRanker.rank(
        subset,
    )
)

print()

print(

subset[
[
"portfolio_rank",

"scheme_code",

"portfolio_score",

]
].head(15)

)