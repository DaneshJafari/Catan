def lower_bound(items, target, key=None):
    key_fn = key if key is not None else (lambda x: x)
    left = 0
    right = len(items)

    while left < right:
        mid = (left + right) // 2
        if key_fn(items[mid]) < target:
            left = mid + 1
        else:
            right = mid
    return left


def upper_bound(items, target, key=None):
    key_fn = key if key is not None else (lambda x: x)
    left = 0
    right = len(items)

    while left < right:
        mid = (left + right) // 2
        if key_fn(items[mid]) <= target:
            left = mid + 1
        else:
            right = mid
    return left


def binary_search(items, target, key=None):
    key_fn = key if key is not None else (lambda x: x)
    idx = lower_bound(items, target, key=key_fn)
    if idx < len(items) and key_fn(items[idx]) == target:
        return idx
    return -1


def range_search(items, low, high, key=None):
    if low > high or len(items) == 0:
        return []

    start = lower_bound(items, low, key=key)
    end = upper_bound(items, high, key=key)
    return [items[i] for i in range(start, end)]
