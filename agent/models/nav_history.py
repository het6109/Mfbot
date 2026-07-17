"""
NAV history model.
"""

from datetime import date

from pydantic import BaseModel


class NavHistory(BaseModel):

    scheme_code: int

    nav_date: date

    nav: float