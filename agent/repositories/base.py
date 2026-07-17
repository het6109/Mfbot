"""
Base repository.
"""

from typing import Type

import pandas as pd
from pydantic import BaseModel

from agent.core.database import run_query


class BaseRepository:
    """
    Base repository that provides common database helpers.
    """

    def query(self, sql: str, params=()):
        return run_query(sql, params)

    @staticmethod
    def _clean_record(record: dict) -> dict:
        """
        Convert pandas NaN values into Python None.

        SQLite NULL -> pandas NaN -> Python None
        """

        cleaned = {}

        for key, value in record.items():

            if pd.isna(value):
                cleaned[key] = None
            else:
                cleaned[key] = value

        return cleaned

    def first(
        self,
        model: Type[BaseModel],
        sql: str,
        params=(),
    ):

        df = self.query(sql, params)

        if df.empty:
            return None

        record = self._clean_record(
            df.iloc[0].to_dict()
        )

        return model.model_validate(record)

    def many(
        self,
        model: Type[BaseModel],
        sql: str,
        params=(),
    ):

        df = self.query(sql, params)

        return [
            model.model_validate(
                self._clean_record(record)
            )
            for record in df.to_dict("records")
        ]