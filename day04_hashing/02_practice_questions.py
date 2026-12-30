"""
Day 4 — Practice Questions (Write from scratch using plain dict — NO Counter, NO AI autocomplete!)
Run this file with:
    python3 day04_hashing/02_practice_questions.py
"""


# ==============================================================================
# Question 1: Count Frequencies of Elements (Striver Step 1.6)
# ==============================================================================
# Given a list of integers `arr`, return a dictionary mapping each unique
# element to the number of times it appears.
# Rule: Do NOT use `collections.Counter`. Use a plain `dict`.
#
# Examples:
#   count_frequencies([10, 5, 10, 15, 10, 5]) -> {10: 3, 5: 2, 15: 1}
#   count_frequencies([1, 1, 1])              -> {1: 3}
#   count_frequencies([])                     -> {}
#
# Target Complexity: O(N) time, O(N) space.


def count_frequencies(arr):
    freq={}

    for x in arr:
        freq[x]=freq.get(x,0)+1
    return freq


# ==============================================================================
# Question 2: Find Highest and Lowest Frequency Element (Striver Step 1.6)
# ==============================================================================
# Given a non-empty list of integers `arr`, return a tuple:
#     (max_freq_element, min_freq_element)
#
# Tie-breaker:
#   - If multiple elements share the highest frequency, pick the SMALLEST value.
#   - If multiple elements share the lowest frequency, pick the SMALLEST value.
#
# Examples:
#   highest_lowest_freq([10, 5, 10, 15, 10, 5]) -> (10, 15)   # 10->3, 5->2, 15->1
#   highest_lowest_freq([2, 2, 3, 4, 4, 2])     -> (2, 3)     # 2->3, 4->2, 3->1
#   highest_lowest_freq([4, 4, 2, 2])           -> (2, 2)     # tie -> smallest (2)
#   highest_lowest_freq([7])                    -> (7, 7)
#
# Hint:
#   1. First build the frequency dict (you can even call `count_frequencies(arr)`!).
#   2. Loop through `for num, count in freq.items():` and track best max & min.
#
# Target Complexity: O(N) time, O(N) space.


def highest_lowest_freq(arr):
    freq = {}
    for x in arr:
        freq[x] = freq.get(x, 0) + 1
    max_freq, max_elem = float("-inf"), None
    min_freq, min_elem = float("inf"), None
    for num, count in freq.items():
        if count > max_freq or (count == max_freq and num < max_elem):
            max_freq = count
            max_elem = num
        if count < min_freq or (count == min_freq and num < min_elem):
            min_freq = count
            min_elem = num

    return (max_elem, min_elem)



# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
def run_tests():
    q1_cases = [
        ([10, 5, 10, 15, 10, 5], {10: 3, 5: 2, 15: 1}),
        ([1, 1, 1], {1: 3}),
        ([], {}),
        ([-1, -1, 0, 2, 0], {-1: 2, 0: 2, 2: 1}),
    ]
    print("--- Testing Question 1: count_frequencies ---")
    for arr, expected in q1_cases:
        got = count_frequencies(arr)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  count_frequencies({arr}) -> {status}")

    q2_cases = [
        ([10, 5, 10, 15, 10, 5], (10, 15)),
        ([2, 2, 3, 4, 4, 2], (2, 3)),
        ([4, 4, 2, 2], (2, 2)),
        ([7], (7, 7)),
        ([5, 1, 5, 2, 1, 3], (1, 2)),
    ]
    print("\n--- Testing Question 2: highest_lowest_freq ---")
    for arr, expected in q2_cases:
        got = highest_lowest_freq(arr)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  highest_lowest_freq({arr}) -> {status}")


if __name__ == "__main__":
    run_tests()
