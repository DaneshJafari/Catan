def merge_sort(items, key=None, reverse=False):
    n = len(items)
    copied = [items[i] for i in range(n)]
    if n <= 1:
        return copied

    key_fn = key if key is not None else (lambda x: x)
    return _merge_sort(copied, key_fn, reverse)


def _merge_sort(arr, key_fn, reverse):
    n = len(arr)
    if n <= 1:
        return arr

    mid = n // 2
    left = _merge_sort(arr[:mid], key_fn, reverse)
    right = _merge_sort(arr[mid:], key_fn, reverse)
    return _merge(left, right, key_fn, reverse)


def _merge(left, right, key_fn, reverse):
    merged = [None] * (len(left) + len(right))
    i = 0
    j = 0
    k = 0

    while i < len(left) and j < len(right):
        left_key = key_fn(left[i])
        right_key = key_fn(right[j])

        if (not reverse and left_key <= right_key) or (reverse and left_key >= right_key):
            merged[k] = left[i]
            i += 1
        else:
            merged[k] = right[j]
            j += 1
        k += 1

    while i < len(left):
        merged[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        merged[k] = right[j]
        j += 1
        k += 1

    return merged
