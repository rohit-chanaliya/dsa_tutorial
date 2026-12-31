"""
Day 5 — Practice Questions (No AI autocomplete!)
Run this file with:
    python3 day05_sorting/02_practice_questions.py
"""


# ==============================================================================
# Question 1: Selection Sort (Brute Force — Striver Step 2.1)
# ==============================================================================
# Sort the list `arr` in ascending order using Selection Sort and return it.
# Rule: Do NOT use `.sort()` or `sorted()`. Implement the two loops from scratch.
#
# Examples:
#   selection_sort([64, 25, 12, 22, 11]) -> [11, 12, 22, 25, 64]
#   selection_sort([5, 1, 4, 2, 8])      -> [1, 2, 4, 5, 8]
#   selection_sort([])                   -> []
#
# Target Complexity: O(N^2) time, O(1) extra space.


def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


# ==============================================================================
# Question 2: Sort by Frequency (DESC), then Value (ASC) — Custom Comparator
# ==============================================================================
# Given a list of integers `arr`, return a NEW list sorted such that:
#   1. Higher frequency elements come FIRST (descending count).
#   2. If two elements have the SAME frequency, SMALLER value comes FIRST (ascending).
#
# Hint:
#   - Reuse your Day 4 skill: build a `freq` dict first!
#   - Then use `sorted(arr, key=lambda x: ...)` with a tuple key.
#
# Examples:
#   sort_by_freq_then_val([1, 1, 2, 2, 2, 3])     -> [2, 2, 2, 1, 1, 3]
#   sort_by_freq_then_val([4, 4, 2, 2, 3])        -> [2, 2, 4, 4, 3]
#   sort_by_freq_then_val([5, 3, 1])              -> [1, 3, 5]
#   sort_by_freq_then_val([])                     -> []
#
# Target Complexity: O(N log N) time, O(N) space.


def sort_by_freq_then_val(arr):
    freq = {}

    for x in arr:
        freq[x] = freq.get(x, 0) + 1
    return sorted(arr, key=lambda x: (-freq[x], x))


# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
def run_tests():
    q1_cases = [
        ([64, 25, 12, 22, 11], [11, 12, 22, 25, 64]),
        ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
        ([1], [1]),
        ([], []),
        ([3, -1, 0, -1, 2], [-1, -1, 0, 2, 3]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
    ]
    print("--- Testing Question 1: selection_sort ---")
    for arr, expected in q1_cases:
        got = selection_sort(arr.copy())
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  selection_sort({arr}) -> {status}")

    q2_cases = [
        ([1, 1, 2, 2, 2, 3], [2, 2, 2, 1, 1, 3]),
        ([4, 4, 2, 2, 3], [2, 2, 4, 4, 3]),
        ([5, 3, 1], [1, 3, 5]),
        ([], []),
        ([7, 7, 7], [7, 7, 7]),
        ([-1, -1, 2, 2, 0], [-1, -1, 2, 2, 0]),
    ]
    print("\n--- Testing Question 2: sort_by_freq_then_val ---")
    for arr, expected in q2_cases:
        got = sort_by_freq_then_val(arr)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  sort_by_freq_then_val({arr}) -> {status}")


if __name__ == "__main__":
    run_tests()
