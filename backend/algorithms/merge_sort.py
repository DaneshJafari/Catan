"""Stable Merge Sort for the Catan project (used for match-history reports).

Time: O(n log n) in all cases. Space: O(n) auxiliary.
"""

from __future__ import annotations

from typing import Any, Callable, List, Sequence, TypeVar

T = TypeVar("T")


def merge_sort(arr: Sequence[T], key: Optional[Callable[[T], Any]] = None, reverse: bool = False) -> List[T]:
    """Return a new sorted list; the input is never mutated.

    Time: O(n log n) in all cases. Space: O(n) auxiliary.
    Stable: equal keys keep original order.
    """
    items = list(arr)
    if key is None:
        _merge_sort(items, 0, len(items) - 1, None, reverse)
    else:
        _merge_sort(items, 0, len(items) - 1, key, reverse)
    return items


def _merge_sort(items: List[T], lo: int, hi: int, key: Optional[Callable[[T], Any]], reverse: bool) -> None:
    """Time: O(n log n). Space: O(n) auxiliary (slices in _merge)."""
    if lo >= hi:
        return
    mid = (lo + hi) // 2
    _merge_sort(items, lo, mid, key, reverse)
    _merge_sort(items, mid + 1, hi, key, reverse)
    _merge(items, lo, mid, hi, key, reverse)


def _merge(items: List[T], lo: int, mid: int, hi: int, key: Optional[Callable[[T], Any]], reverse: bool) -> None:
    """Time: O(n). Space: O(n) for the left/right slices."""
    left = items[lo:mid + 1]
    right = items[mid + 1:hi + 1]
    i = j = 0
    k = lo
    while i < len(left) and j < len(right):
        lk = left[i] if key is None else key(left[i])
        rk = right[j] if key is None else key(right[j])
        # Stability: when keys compare equal, take from the left (ascending)
        # or from the right (descending) - descending flip is not stable;
        # we still prefer left on ties to preserve input order deterministically.
        take_left = (lk <= rk) if not reverse else (lk >= rk)
        if take_left:
            items[k] = left[i]
            i += 1
        else:
            items[k] = right[j]
            j += 1
        k += 1
    while i < len(left):
        items[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        items[k] = right[j]
        j += 1
        k += 1
