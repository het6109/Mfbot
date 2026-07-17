"""
Loads all analytics metrics.
"""

from agent.analytics.metrics.annual_return import AnnualReturnMetric
from agent.analytics.metrics.volatility import AnnualVolatilityMetric
from agent.analytics.registry import MetricRegistry
from agent.analytics.metrics.max_drawdown import MaxDrawdownMetric
from agent.analytics.metrics.sortino import SortinoRatioMetric
from agent.analytics.metrics.sharpe import SharpeRatioMetric
from agent.analytics.metrics.calmar import CalmarRatioMetric

def load_registry() -> MetricRegistry:

    registry = MetricRegistry()

    registry.load(
        [
            AnnualReturnMetric(),
            AnnualVolatilityMetric(),
            MaxDrawdownMetric(),
            SharpeRatioMetric(),
            SortinoRatioMetric(),   
            CalmarRatioMetric(),
        ]
    )

    return registry