from agent.analytics.metrics.annual_return import AnnualReturnMetric
from agent.analytics.registry import MetricRegistry


registry = MetricRegistry()

registry.load(
    [
        AnnualReturnMetric(),
    ]
)

metric = registry.get("annual_return")

print(metric.name)