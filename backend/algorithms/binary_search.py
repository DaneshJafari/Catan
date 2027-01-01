"""Binary-search bounds and [a, b] range query (no bisect module).

Time: lower_bound/upper_bound O(log n); range_query O(log n + k).
Space: O(k) for the result.
"""

from __future__ import annotations
from typing import Any, Callable, List, Optional, Sequence, TypeVar

from backend.ds.dynamic_array import DynamicArray

T = TypeVar("T")


def lower_bound(arr: Sequence[T], target: Any, key: Optional[Callable[[T], Any]] = None) -> int:
    """First index i with key(arr[i]) >= target, or len(arr).

    Time: O(log n). Space: O(1).
    """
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
    """First index i with key(arr[i]) > target, or len(arr).

    Time: O(log n). Space: O(1).
    """
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        val = arr[mid] if key is None else key(arr[mid])
        if val <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def range_query(arr: Sequence[T], a: Any, b: Any, key: Optional[Callable[[T], Any]] = None):
    """Return elements with a <= key(x) <= b. O(log n + k), non-mutating.

    Time: O(log n + k). Space: O(k).
    """
    is_da = isinstance(arr, DynamicArray)
    if a > b:
        return DynamicArray() if is_da else []
    lo = lower_bound(arr, a, key)
    hi = upper_bound(arr, b, key)
    if is_da:
        out = DynamicArray()
        for i in range(lo, hi):
            out.append(arr[i])
        return out
    return [arr[i] for i in range(lo, hi)]
