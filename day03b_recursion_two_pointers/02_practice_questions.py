"""
Day 3.5 — Practice Questions (Write from scratch using RECURSION — no loops, no AI autocomplete!)
Run this file with:
    python3 day03b_recursion_two_pointers/02_practice_questions.py
"""


# ==============================================================================
# Question 1: Reverse an Array In-Place (Striver Step 1.5)
# ==============================================================================
# Given a list `arr` and indices `left`, `right`, reverse `arr` IN-PLACE using
# RECURSION and return `arr`.
# Rule: Do NOT use a loop, `arr.reverse()`, or slicing `arr[::-1]`.
#
# Examples:
#   reverse_array([1, 2, 3, 4], 0, 3)    -> [4, 3, 2, 1]
#   reverse_array([1, 2, 3, 4, 5], 0, 4) -> [5, 4, 3, 2, 1]
#   reverse_array([42], 0, 0)            -> [42]
#   reverse_array([], 0, -1)             -> []
#
# Hint:
#   1. Base case: if left >= right: return arr
#   2. Swap arr[left] and arr[right]
#   3. Recurse on (left + 1, right - 1) and return the result!
#
# Target Complexity: O(N) time, O(N) stack space.


def reverse_array(arr, left, right):

    if left >= right:
        return arr
    arr[left], arr[right] = arr[right], arr[left]
    return reverse_array(arr, left + 1, right - 1)


# ==============================================================================
# Question 2: Check if a String is a Palindrome (Striver Step 1.5)
# ==============================================================================
# Given a lowercase string `s` and indices `left`, `right`, return True if `s`
# is a palindrome using RECURSION, otherwise False.
# Rule: Do NOT use a loop or slicing `s[::-1]`.
#
# Examples:
#   is_palindrome_str("madam", 0, 4)  -> True
#   is_palindrome_str("abba", 0, 3)   -> True
#   is_palindrome_str("hello", 0, 4)  -> False
#   is_palindrome_str("a", 0, 0)      -> True
#   is_palindrome_str("", 0, -1)      -> True
#
# Hint:
#   1. Base case: if left >= right: return True
#   2. If s[left] != s[right]: return False
#   3. Otherwise recurse on (left + 1, right - 1)
#
# Target Complexity: O(N) time, O(N) stack space.


def is_palindrome_str(s, left, right):
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return is_palindrome_str(s, left + 1, right - 1)


# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
def run_tests():
    q1_cases = [
        ([1, 2, 3, 4], [4, 3, 2, 1]),
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        ([42], [42]),
        ([], []),
    ]
    print("--- Testing Question 1: reverse_array ---")
    for arr, expected in q1_cases:
        copy = arr[:]
        got = reverse_array(copy, 0, len(copy) - 1)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  reverse_array({arr}) -> {status}")

    q2_cases = [
        ("madam", True),
        ("abba", True),
        ("hello", False),
        ("a", True),
        ("", True),
        ("racecar", True),
        ("abca", False),
    ]
    print("\n--- Testing Question 2: is_palindrome_str ---")
    for s, expected in q2_cases:
        got = is_palindrome_str(s, 0, len(s) - 1)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  is_palindrome_str({s!r}) -> {status}")


if __name__ == "__main__":
    run_tests()
