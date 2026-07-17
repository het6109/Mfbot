from datetime import date

from pydantic import BaseModel


class BenchmarkReturn(BaseModel):
    index_name: str
    index_date: date
    daily_return: float