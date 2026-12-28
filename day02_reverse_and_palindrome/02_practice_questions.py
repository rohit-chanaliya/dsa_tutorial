"""
Day 2 — Practice Questions (Write from scratch, no AI autocomplete!)
Run this file with:
    python3 day02_reverse_and_palindrome/02_practice_questions.py
"""


# ==============================================================================
# Question 1: Reverse a Number (Striver Step 1.4)
# ==============================================================================
# Given a non-negative integer `n` (n >= 0), return the number with its digits reversed.
# Rule: Do NOT convert `n` to a string. Use `% 10` and `// 10`.
#
# Examples:
#   reverse_number(1234) -> 4321
#   reverse_number(1200) -> 21     (leading zeros in reversed number drop naturally)
#   reverse_number(0)    -> 0
#
# Target Complexity: O(log10(N)) time, O(1) extra space.

def reverse_number(n):
    rev=0
    while n>0:
        digit=n%10
        rev=rev*10+digit
        n=n//10
    return rev


# ==============================================================================
# Question 2: Check Armstrong Number (Striver Step 1.4)
# ==============================================================================
# Given a non-negative integer `n` (n >= 0), return True if it is an Armstrong
# number, otherwise False.
#
# Definition: Sum of (each digit ** total_digits) == n.
# Rule: Do NOT convert `n` to a string.
#
# Examples:
#   is_armstrong(153)  -> True   (1^3 + 5^3 + 3^3 = 153)
#   is_armstrong(1634) -> True   (1^4 + 6^4 + 3^4 + 4^4 = 1634)
#   is_armstrong(123)  -> False  (1^3 + 2^3 + 3^3 = 36 != 123)
#   is_armstrong(0)    -> True   (0^1 = 0)
#
# Hint:
#   1. First find `k` (number of digits in `n`). Remember n == 0 has 1 digit!
#   2. Save `original = n` before your while loop changes `n`!
#
# Target Complexity: O(log10(N)) time, O(1) extra space.

def is_armstrong(n):
    original = n
    total = 0
    k = digit_count(n)
    while n > 0:
        last = n % 10
        total = total + (last ** k)
        n = n // 10

    return original == total


def digit_count(n):
    if n == 0:
        return 1
    count = 0
    while n > 0:
        n = n // 10
        count += 1
    return count

# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
def run_tests():
    q1_cases = [
        (1234, 4321),
        (1200, 21),
        (7, 7),
        (0, 0),
    ]
    print("--- Testing Question 1: reverse_number ---")
    for n, expected in q1_cases:
        got = reverse_number(n)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  reverse_number({n}) -> {status}")

    q2_cases = [
        (153, True),
        (1634, True),
        (370, True),
        (123, False),
        (0, True),
        (10, False),
    ]
    print("\n--- Testing Question 2: is_armstrong ---")
    for n, expected in q2_cases:
        got = is_armstrong(n)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  is_armstrong({n}) -> {status}")


if __name__ == "__main__":
    run_tests()
