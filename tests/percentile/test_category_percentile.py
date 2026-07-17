from agent.repositories.scoring_repository import (
    ScoringRepository,
)

from agent.percentile.category_percentile import (
    CategoryPercentileEngine,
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

category = (
    "Equity Scheme - Large & Mid Cap Fund"
)

subset = df[
    df["category"] == category
].copy()

subset = (
    CategoryPercentileEngine.compute(
        subset,
    )
)

print()

print(
    subset[
        [
            "scheme_code",

            "annual_return_pct",

            "sharpe_ratio_pct",

            "max_drawdown_pct",

            "information_ratio_pct",
        ]
    ]
    .head(20)
)