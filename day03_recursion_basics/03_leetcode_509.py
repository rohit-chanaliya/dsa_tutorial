"""
Day 3 — LeetCode 509: Fibonacci Number
Link: https://leetcode.com/problems/fibonacci-number/

Problem:
    The Fibonacci numbers, commonly denoted F(n), form a sequence where each
    number is the sum of the two preceding ones:
        F(0) = 0
        F(1) = 1
        F(n) = F(n - 1) + F(n - 2), for n > 1

    Given `n`, calculate F(n).

Examples:
    n = 2 -> 1   (F(1) + F(0) = 1 + 0 = 1)
    n = 3 -> 2   (F(2) + F(1) = 1 + 1 = 2)
    n = 4 -> 3   (F(3) + F(2) = 2 + 1 = 3)
    n = 0 -> 0

Constraints:
    0 <= n <= 30

Goal for Today:
    Solve it using RECURSION first (remember both base cases: n == 0 and n == 1!).
    After all tests pass, we'll review the recursion tree and how to optimize it
    from O(2^N) to O(N) time and O(1) space.

Run locally with:
    python3 day03_recursion_basics/03_leetcode_509.py
"""


class Solution:
    def fib(self, n: int) -> int:
        if n==0:
           return 0
        if n==1:
            return 1
        return self.fib(n - 1) + self.fib(n - 2)



# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
if __name__ == "__main__":
    sol = Solution()
    cases = [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (6, 8),
        (10, 55),
    ]
    print("--- Testing LeetCode 509: fib ---")
    for n, expected in cases:
        got = sol.fib(n)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  fib({n}) -> {status}")
