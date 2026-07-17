"""
Generic registry used throughout the project.
"""

from typing import Generic, TypeVar


T = TypeVar("T")


class BaseRegistry(Generic[T]):
    """
    Generic registry for pluggable components.
    """

    def __init__(self):

        self._items: dict[str, T] = {}

    # ---------------------------------------------------------

    def register(
        self,
        name: str,
        item: T,
    ) -> None:

        self._items[name] = item

    # ---------------------------------------------------------

    def get(
        self,
        name: str,
    ) -> T | None:

        return self._items.get(name)

    # ---------------------------------------------------------

    def exists(
        self,
        name: str,
    ) -> bool:

        return name in self._items

    # ---------------------------------------------------------

    def all(
        self,
    ) -> list[T]:

        return list(self._items.values())

    # ---------------------------------------------------------

    def names(
        self,
    ) -> list[str]:

        return list(self._items.keys())

    # ---------------------------------------------------------

    def clear(
        self,
    ) -> None:

        self._items.clear()