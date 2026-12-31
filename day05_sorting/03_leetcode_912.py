"""
Day 5 — LeetCode 912: Sort an Array (Striver Step 2.2)
Link: https://leetcode.com/problems/sort-an-array/

Problem:
    Given an array of integers `nums`, sort the array in ascending order and return it.
    You MUST solve the problem WITHOUT using any built-in sort functions
    (`.sort()` / `sorted()`), in O(N log N) time complexity.

Examples:
    nums = [5, 2, 3, 1]       -> [1, 2, 3, 5]
    nums = [5, 1, 1, 2, 0, 0] -> [0, 0, 1, 1, 2, 5]

Constraints:
    1 <= nums.length <= 5 * 10^4
    -5 * 10^4 <= nums[i] <= 5 * 10^4

Why NOT Brute Force (Selection/Bubble/Insertion) or naive Quick Sort?
    - Brute Force is O(N^2) -> TLE when N = 5 * 10^4 (~2.5 * 10^9 ops!).
    - Naive Quick Sort hits O(N^2) on already-sorted / duplicate-heavy test cases.
    - Merge Sort guarantees O(N log N) in Best, Avg, AND Worst case!

Target Complexity: O(N log N) time, O(N) space.

Run locally with:
    python3 day05_sorting/03_leetcode_912.py
"""


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        return merge_sort(nums)


def merge(left, right):
    sorted_list = []
    i, j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1
    while j < len(right):
        sorted_list.append(right[j])
        j += 1
    while i < len(left):
        sorted_list.append(left[i])
        i += 1

    return sorted_list


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([5, 2, 3, 1], [1, 2, 3, 5]),
        ([5, 1, 1, 2, 0, 0], [0, 0, 1, 1, 2, 5]),
        ([1], [1]),
        ([], []),
        ([-5, 3, -1, 0, 2, -5], [-5, -5, -1, 0, 2, 3]),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ([2, 2, 2, 2], [2, 2, 2, 2]),
    ]
    print("--- Testing LeetCode 912: sortArray ---")
    for nums, expected in cases:
        got = sol.sortArray(nums.copy())
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  sortArray({nums}) -> {status}")
