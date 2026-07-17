"""
Service responsible for assembling a complete fund profile.
"""

from __future__ import annotations

from agent.repositories.analytics_repository import AnalyticsRepository
from agent.repositories.benchmark_repository import BenchmarkRepository
from agent.repositories.scheme_repository import SchemeRepository
from agent.repositories.scheme_characteristics_repository import (
    SchemeCharacteristicsRepository,
)