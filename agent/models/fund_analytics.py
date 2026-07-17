from pydantic import BaseModel


class FundAnalytics(BaseModel):

    scheme_code: int

    annual_return: float | None = None
    annual_volatility: float | None = None
    max_drawdown: float | None = None

    sharpe_ratio: float | None = None
    sortino_ratio: float | None = None
    calmar_ratio: float | None = None

    beta: float | None = None
    annual_alpha: float | None = None
    information_ratio: float | None = None
    tracking_error: float | None = None

    rating: float | None = None