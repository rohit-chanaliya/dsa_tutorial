"""
Day 3 — Practice Questions (Write from scratch using RECURSION — no loops, no AI autocomplete!)
Run this file with:
    python3 day03_recursion_basics/02_practice_questions.py
"""


# ==============================================================================
# Question 1: Sum of First N Numbers (Striver Step 1.5)
# ==============================================================================
# Given a non-negative integer `n` (n >= 0), return 1 + 2 + ... + n using RECURSION.
# Rule: Do NOT use a for/while loop or the formula n*(n+1)//2.
#
# Examples:
#   sum_n(5) -> 15   (5 + 4 + 3 + 2 + 1)
#   sum_n(1) -> 1
#   sum_n(0) -> 0
#
# Target Complexity: O(N) time, O(N) stack space.


def sum_n(n):
    # TODO: Write your recursive code here
    if n == 0:
        return 0
    return sum_n(n - 1) + n


# ==============================================================================
# Question 2: Factorial of N (Striver Step 1.5)
# ==============================================================================
# Given a non-negative integer `n` (n >= 0), return n! using RECURSION.
# Rule: Do NOT use a for/while loop or math.factorial().
#
# Examples:
#   factorial(5) -> 120   (5 * 4 * 3 * 2 * 1)
#   factorial(1) -> 1
#   factorial(0) -> 1     (by definition, 0! = 1)
#
# Target Complexity: O(N) time, O(N) stack space.


def factorial(n):
    if n == 0:
        return 1
    return factorial(n - 1) * n


# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
def run_tests():
    q1_cases = [
        (5, 15),
        (1, 1),
        (0, 0),
        (10, 55),
    ]
    print("--- Testing Question 1: sum_n ---")
    for n, expected in q1_cases:
        got = sum_n(n)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  sum_n({n}) -> {status}")

    q2_cases = [
        (5, 120),
        (3, 6),
        (1, 1),
        (0, 1),
    ]
    print("\n--- Testing Question 2: factorial ---")
    for n, expected in q2_cases:
        got = factorial(n)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  factorial({n}) -> {status}")


if __name__ == "__main__":
    run_tests()
