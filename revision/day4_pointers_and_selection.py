"""
Revision Day 4: Two Pointers + Selection Sort

Rule: purana solution mat dekho. 15 min try karo, atak gaye toh dekh lo
aur agle din dobara likho.

Run:
    python3 revision/day4_pointers_and_selection.py
"""

from checker import check


# LC 125: sirf letters/digits dekho, capital/small same maano.
# Kya s aage-peeche se same hai?
# "A man, a plan, a canal: Panama" -> True
def is_palindrome(s):
    pass


# Selection Sort se arr sort karke return karo. (.sort()/sorted() mat use karna)
# [64, 25, 12] -> [12, 25, 64]
def selection_sort(arr):
    pass


# ===== Tests (iske neeche edit mat karo) =====
if __name__ == "__main__":
    check(is_palindrome, [
        (('A man, a plan, a canal: Panama',), True),
        (('race a car',), False),
        ((' ',), True),
        (('0P',), False),
        (('a.',), True),
        (('.,',), True),
    ])
    check(selection_sort, [
        (([64, 25, 12, 22, 11],), [11, 12, 22, 25, 64]),
        (([3, -1, 0, -1, 2],), [-1, -1, 0, 2, 3]),
        (([1, 2, 3],), [1, 2, 3]),
        (([1],), [1]),
        (([],), []),
    ])
