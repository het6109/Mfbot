"""
Database utilities.
"""

from contextlib import contextmanager
import sqlite3

import pandas as pd

from agent.core.config import DATABASE_PATH
from agent.core.logger import logger


@contextmanager
def get_connection():
    """
    Create a SQLite connection.
    """

    logger.debug(f"Opening database: {DATABASE_PATH}")

    conn = sqlite3.connect(DATABASE_PATH)

    try:
        yield conn

    finally:
        conn.close()


def run_query(query: str, params=()):
    """
    Execute a SELECT query and return a DataFrame.
    """

    with get_connection() as conn:

        return pd.read_sql_query(
            query,
            conn,
            params=params,
        )