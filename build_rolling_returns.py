"""
Build rolling return statistics.
"""

from __future__ import annotations

import sqlite3

import pandas as pd
from tqdm import tqdm

from agent.rolling.calculator import RollingReturnCalculator

DB_PATH = "mf.db"

ROLLING_WINDOWS = [

    ("30D", 30),

    ("60D", 60),

    ("90D", 90),

]

INSERT_SQL = """
INSERT OR REPLACE INTO fund_rolling_returns(

    scheme_code,

    rolling_period,

    avg_return,

    median_return,

    best_return,

    worst_return,

    std_return,

    positive_ratio,

    observations,

    updated_at

)

VALUES(

?,?,?,?,?,?,?,?,?,?

)
"""


def main():

    with sqlite3.connect(DB_PATH) as conn:

        print("Loading NAV history...")

        df = pd.read_sql_query(
            """
            SELECT

                scheme_code,
                nav_date,
                nav

            FROM nav_history

            ORDER BY
                scheme_code,
                nav_date
            """,
            conn,
            parse_dates=["nav_date"],
        )

        print(f"Loaded {len(df):,} NAV rows")

        grouped = df.groupby(
            "scheme_code",
            sort=False,
        )

        rows = []

        for scheme_code, group in tqdm(

            grouped,

            desc="Rolling Returns",

        ):

            for label, days in ROLLING_WINDOWS:

                result = RollingReturnCalculator.calculate(

                    scheme_code=scheme_code,

                    nav_history=group,

                    window_days=days,

                    label=label,

                )

                if result is None:
                    continue

                rows.append(

                    (

                        result.scheme_code,

                        result.rolling_period,

                        result.avg_return,

                        result.median_return,

                        result.best_return,

                        result.worst_return,

                        result.std_return,

                        result.positive_ratio,

                        result.observations,

                        result.updated_at.isoformat(),

                    )

                )

        print(f"Writing {len(rows):,} rows...")

        conn.executemany(
            INSERT_SQL,
            rows,
        )

        conn.commit()

    print("Done.")


if __name__ == "__main__":
    main()