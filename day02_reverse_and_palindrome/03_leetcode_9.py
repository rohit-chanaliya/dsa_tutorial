"""
Day 2 — LeetCode 9: Palindrome Number
Link: https://leetcode.com/problems/palindrome-number/

Problem:
    Given an integer `x`, return True if `x` is a palindrome, and False otherwise.

Examples:
    x = 121  -> True   (reads 121 left-to-right and right-to-left)
    x = -121 -> False  (from left to right it reads -121; reversed it becomes 121-)
    x = 10   -> False  (reads 01 from right to left)
    x = 0    -> True

Constraints:
    -2^31 <= x <= 2^31 - 1

Follow-up (Interview Requirement):
    Solve it WITHOUT converting the integer to a string!

Run locally with:
    python3 day02_reverse_and_palindrome/03_leetcode_9.py
"""


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        rev = 0
        while x > rev:
            rev = rev * 10 + x % 10
            x = x // 10
        return x == rev or x == rev // 10


# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
if __name__ == "__main__":
    sol = Solution()
    cases = [
        (121, True),
        (-121, False),
        (10, False),
        (0, True),
        (11, True),
        (1221, True),
        (12321, True),
        (123, False),
    ]
    print("--- Testing LeetCode 9: isPalindrome ---")
    for x, expected in cases:
        got = sol.isPalindrome(x)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  isPalindrome({x}) -> {status}")
