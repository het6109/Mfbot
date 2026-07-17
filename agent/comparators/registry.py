"""
Registry for financial metric comparators.
"""

from agent.comparators.base import BaseComparator
from agent.core.base_registry import BaseRegistry


class ComparatorRegistry(BaseRegistry[BaseComparator]):
    """
    Registry responsible for managing all financial
    metric comparators.
    """

    # ---------------------------------------------------------

    def register(
        self,
        comparator: BaseComparator,
    ) -> None:

        if self.exists(comparator.name):
            raise ValueError(
                f"{comparator.name} comparator already registered."
            )

        super().register(
            comparator.name,
            comparator,
        )

    # ---------------------------------------------------------

    def get_all(
        self,
    ) -> list[BaseComparator]:

        return self.all()