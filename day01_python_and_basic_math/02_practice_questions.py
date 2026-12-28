"""
Day 1 — Practice Questions (Write from scratch, no AI autocomplete!)
Run this file with:
    python3 day01_python_and_basic_math/02_practice_questions.py
"""


# ==============================================================================
# Question 1: Find Maximum in a List
# ==============================================================================
# Given a non-empty list of integers `nums`, return the largest number.
# Rule: Do NOT use Python's built-in `max()` or `sort()`.
#
# Examples:
#   find_max([3, 7, 2, 9, 5]) -> 9
#   find_max([-5, -2, -9])    -> -2   (Watch out! Don't start with best = 0!)
#
# Target Complexity: O(N) time, O(1) extra space.



def find_max(nums):
    max_no = nums[0]
    for val in nums:
        max_no = max(max_no, val)
    return max_no


# ==============================================================================
# Question 2: Count Digits (Striver Step 1.4)
# ==============================================================================
# Given a non-negative integer `n` (n >= 0), return how many digits it has.
# Rule: Use a `while` loop with `// 10` (do NOT convert to str).
#
# Examples:
#   count_digits(1234) -> 4
#   count_digits(7)    -> 1
#   count_digits(0)    -> 1   (Edge case! Handle n == 0 carefully)
#
# Target Complexity: O(log10(N)) time, O(1) extra space.

def count_digits(n):
    if n==0:
        return 1
    counter=0
    while n > 0:
        n=n//10
        counter+=1
    return counter




# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
def run_tests():
    q1_cases = [
        ([3, 7, 2, 9, 5], 9),
        ([-5, -2, -9], -2),
        ([42], 42),
        ([0, 0, 0], 0),
    ]
    print("--- Testing Question 1: find_max ---")
    for nums, expected in q1_cases:
        got = find_max(nums)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  find_max({nums}) -> {status}")

    q2_cases = [
        (1234, 4),
        (7, 1),
        (0, 1),
        (100000, 6),
    ]
    print("\n--- Testing Question 2: count_digits ---")
    for n, expected in q2_cases:
        got = count_digits(n)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  count_digits({n}) -> {status}")


if __name__ == "__main__":
    run_tests()
