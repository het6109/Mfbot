from __future__ import annotations

from pydantic import BaseModel


class FundEvaluation(BaseModel):

    scheme_code: int

    manager_skill: str

    portfolio_quality: str

    cost_efficiency: str

    consistency: str

    overall: str

    explanation: str