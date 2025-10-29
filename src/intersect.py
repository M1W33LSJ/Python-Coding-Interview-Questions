"""Utility module for intersect function used in notebook and tests."""
from typing import Iterable, List, TypeVar

T = TypeVar("T")


def intersect(a: Iterable[T], b: Iterable[T]) -> List[T]:
    """Return the intersection of two iterables as a list.

    The result contains each element from the intersection once. Order is not guaranteed.
    """
    set_a = set(a)
    set_b = set(b)
    if len(set_a) < len(set_b):
        return [x for x in set_a if x in set_b]
    else:
        return [x for x in set_b if x in set_a]
