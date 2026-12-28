"""
Day 1 — LeetCode 1295: Find Numbers with Even Number of Digits
Link: https://leetcode.com/problems/find-numbers-with-even-number-of-digits/

Problem:
    Given an array `nums` of integers, return how many of them contain
    an EVEN number of digits.

Examples:
    nums = [12, 345, 2, 6, 7896] -> 2
        Explanation: 12 (2 digits, even) and 7896 (4 digits, even).
    nums = [555, 901, 482, 1771] -> 1
        Explanation: Only 1771 has 4 digits (even).

Constraints:
    1 <= len(nums) <= 500
    1 <= nums[i] <= 10^5

Note on LeetCode Syntax:
    LeetCode wraps your function inside `class Solution:`.
    - `self` is just required as the first parameter inside a class method.
    - `nums: list[int] -> int` are optional type hints (input is a list of ints, returns an int).
    You can reuse the `count_digits` idea from Question 2!

Run locally with:
    python3 day01_python_and_basic_math/03_leetcode_1295.py
"""


class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        even_count = 0
        for val in nums:
            digit_count = 0
            while val > 0:
                val = val // 10
                digit_count += 1
            if digit_count % 2 == 0:
                even_count += 1
        return even_count



# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
if __name__ == "__main__":
    sol = Solution()
    cases = [
        ([12, 345, 2, 6, 7896], 2),
        ([555, 901, 482, 1771], 1),
        ([1, 22, 333, 4444], 2),
        ([9], 0),
    ]
    print("--- Testing LeetCode 1295: findNumbers ---")
    for nums, expected in cases:
        got = sol.findNumbers(nums)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  findNumbers({nums}) -> {status}")
