"""
Build advanced analytics for all mutual funds.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime

import pandas as pd
from tqdm import tqdm

from agent.analytics.engine import AnalyticsEngine
from agent.analytics.models import AnalyticsInput
from agent.analytics.registry_loader import load_registry

DB_PATH = "mf.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS fund_analytics (

    scheme_code INTEGER PRIMARY KEY,

    annual_return REAL,

    annual_volatility REAL,

    updated_at TEXT

);
"""


def main() -> None:

    timestamp = datetime.now().isoformat()

    registry = load_registry()

    engine = AnalyticsEngine(
        registry,
    )

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute(CREATE_TABLE_SQL)

        print("Loading daily returns...")

        df = pd.read_sql_query(
            """
            SELECT

                scheme_code,
                nav_date,
                daily_return

            FROM mf_daily_returns

            ORDER BY
                scheme_code,
                nav_date
            """,
            conn,
        )

        print(
            f"Loaded {len(df):,} daily return rows"
        )

        results: list[
            tuple[int, float | None, float |None,float | None,float | None,float | None, str]
        ] = []

        grouped = df.groupby(
            "scheme_code",
            sort=False,
        )

        for scheme_code, group in tqdm(
            grouped,
            desc="Computing Analytics",
        ):

            analytics = engine.compute(
                AnalyticsInput(
                    returns=group["daily_return"],
                )
            )

            results.append(
                (
                    int(scheme_code),
                    analytics.metrics.get("annual_return"),
                    analytics.metrics.get("annual_volatility"),
                    analytics.metrics.get("max_drawdown"),
                    analytics.metrics.get("sharpe_ratio"),
                    analytics.metrics.get("sortino_ratio"),
                    analytics.metrics.get("calmar_ratio"),
                    timestamp,
                )
            )

        conn.executemany(
            """
            INSERT OR REPLACE INTO fund_analytics(

                scheme_code,
                annual_return,
                annual_volatility,
                max_drawdown,
                sharpe_ratio,
                sortino_ratio,
                calmar_ratio,
                updated_at

            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            results,
        )

        conn.commit()

    print()
    print(f"Funds processed : {len(results):,}")
    print("Analytics build complete.")


if __name__ == "__main__":
    main()