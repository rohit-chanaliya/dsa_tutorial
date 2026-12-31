"""
Revision Day 2: Recursion (loop mat lagana)

Rule: purana solution mat dekho. 15 min try karo, atak gaye toh dekh lo
aur agle din dobara likho.

Run:
    python3 revision/day2_recursion.py
"""

from checker import check


# n! nikalo, recursion se.
# 5 -> 120
def factorial(n):
    pass


# arr ko left se right tak ulta karke return karo, recursion se.
# [1, 2, 3, 4], 0, 3 -> [4, 3, 2, 1]
def reverse_array(arr, left, right):
    pass


# ===== Tests (iske neeche edit mat karo) =====
if __name__ == "__main__":
    check(factorial, [
        ((5,), 120),
        ((3,), 6),
        ((1,), 1),
        ((0,), 1),
    ])
    check(reverse_array, [
        (([1, 2, 3, 4], 0, 3), [4, 3, 2, 1]),
        (([1, 2, 3, 4, 5], 0, 4), [5, 4, 3, 2, 1]),
        (([42], 0, 0), [42]),
        (([], 0, -1), []),
    ])
