from dsa.sorting import quicksort


def test_quicksort_empty():
    assert quicksort([]) == []


def test_quicksort_sorted():
    assert quicksort([1, 2, 3]) == [1, 2, 3]


def test_quicksort_unsorted():
    assert quicksort([3, 1, 2]) == [1, 2, 3]


def test_quicksort_duplicates():
    assert quicksort([3, 1, 2, 1]) == [1, 1, 2, 3]
