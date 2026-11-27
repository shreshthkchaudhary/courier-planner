"""
sorting.py
Phase 2a: Multi-Criteria Parcel Sorting.
Compares Merge Sort (O(N log N)), Quick Sort (O(N log N) avg), and Insertion Sort (O(N^2)).
Student: Shreshth Kumar Chaudhary | Faculty In-Charge: Ms. Ruchika Bhakhar
"""
from typing import List, Tuple, Any

def parcel_sort_key(p: dict) -> Tuple[int, int, int]:
    """
    Multi-criteria sorting priority:
    1. Earliest deadline (ascending - urgent deadlines first)
    2. Higher priority score (descending - breaking ties by importance)
    3. Lighter weight (ascending - secondary tie-breaker)
    """
    return (p["deadline"], -p["priority"], p["weight"])

def merge_sort(items: List[dict], key_fn=parcel_sort_key) -> List[dict]:
    """
    Divide-and-Conquer Merge Sort.
    Guaranteed O(N log N) time complexity and stable ordering.
    """
    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key_fn)
    right = merge_sort(items[mid:], key_fn)

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key_fn(left[i]) <= key_fn(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def quick_sort(items: List[dict], key_fn=parcel_sort_key) -> List[dict]:
    """
    Recursive Quick Sort with middle element pivot.
    Average: O(N log N), Worst: O(N^2).
    """
    if len(items) <= 1:
        return list(items)
    pivot = key_fn(items[len(items) // 2])
    left = [x for x in items if key_fn(x) < pivot]
    mid = [x for x in items if key_fn(x) == pivot]
    right = [x for x in items if key_fn(x) > pivot]
    return quick_sort(left, key_fn) + mid + quick_sort(right, key_fn)

def insertion_sort(items: List[dict], key_fn=parcel_sort_key) -> List[dict]:
    """
    Incremental Insertion Sort.
    Time Complexity: O(N^2) worst/average, O(N) best.
    Used for empirical algorithmic contrast against Merge Sort.
    """
    arr = [dict(x) for x in items]
    for i in range(1, len(arr)):
        current = arr[i]
        curr_key = key_fn(current)
        j = i - 1
        while j >= 0 and key_fn(arr[j]) > curr_key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr
