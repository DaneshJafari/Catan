"""Binary-search bounds and [a, b] range query (no bisect module)."""

from __future__ import annotations
from typing import Any, Callable, List, Optional, Sequence, TypeVar

T = TypeVar("T")


def lower_bound(arr: Sequence[T], target: Any, key: Optional[Callable[[T], Any]] = None) -> int:
    """First index i with key(arr[i]) >= target, or len(arr)."""
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        val = arr[mid] if key is None else key(arr[mid])
        if val < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(arr: Sequence[T], target: Any, key: Optional[Callable[[T], Any]] = None) -> int:
    """First index i with key(arr[i]) > target, or len(arr)."""
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        val = arr[mid] if key is None else key(arr[mid])
        if val <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def range_query(arr: Sequence[T], a: Any, b: Any, key: Optional[Callable[[T], Any]] = None) -> List[T]:
    """Return elements with a <= key(x) <= b (O(log n + k))."""
    if a > b:
        return []
    return list(arr[lower_bound(arr, a, key):upper_bound(arr, b, key)])
