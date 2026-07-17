import pandas as pd

from agent.analytics.engine import AnalyticsEngine
from agent.analytics.models import AnalyticsInput
from agent.analytics.registry import MetricRegistry

from agent.analytics.metrics.annual_return import (
    AnnualReturnMetric,
)


registry = MetricRegistry()

registry.load(
    [
        AnnualReturnMetric(),
    ]
)

engine = AnalyticsEngine(registry)

returns = pd.Series(
    [
        0.01,
        -0.005,
        0.004,
        0.003,
        0.002,
    ]
)

result = engine.compute(
    AnalyticsInput(
        returns=returns,
    )
)

print(result.metrics)