"""
Registry for context serializers.
"""

from agent.ai.serializers.base import BaseSerializer
from agent.ai.serializers.fund_comparison_serializer import (
    FundComparisonSerializer,
)
from agent.ai.serializers.fund_profile_serializer import (
    FundProfileSerializer,
)

from agent.core.base_registry import BaseRegistry

from agent.models.fund_comparison import FundComparison
from agent.models.fund_profile import FundProfile


class SerializerRegistry(
    BaseRegistry[BaseSerializer]
):

    def __init__(self):

        super().__init__()

        self.register(
            FundComparison,
            FundComparisonSerializer(),
        )

        self.register(
            FundProfile,
            FundProfileSerializer(),
        )

    # -----------------------------------------------------

    def register(
        self,
        model: type,
        serializer: BaseSerializer,
    ) -> None:

        super().register(
            model.__name__,
            serializer,
        )

    # -----------------------------------------------------

    def get_serializer(
        self,
        model: type,
    ) -> BaseSerializer | None:

        return self.get(
            model.__name__
        )