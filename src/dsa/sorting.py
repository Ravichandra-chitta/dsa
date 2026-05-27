from typing import List


def quicksort(a: List[int]) -> List[int]:
    """Return a sorted copy of the list using quicksort (recursive)."""
    if len(a) <= 1:
        return a[:]
    pivot = a[len(a) // 2]
    left = [x for x in a if x < pivot]
    middle = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return quicksort(left) + middle + quicksort(right)
