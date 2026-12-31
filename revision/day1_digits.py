"""
Revision Day 1: Digits

Rule: purana solution mat dekho. 15 min try karo, atak gaye toh dekh lo
aur agle din dobara likho.

Run:
    python3 revision/day1_digits.py
"""

from checker import check


# n mein kitne digits hain? (n >= 0, string mat banao)
# 1234 -> 4
def count_digits(n):
    pass


# Number ulta karo. (n >= 0, string mat banao)
# 1234 -> 4321, 1200 -> 21
def reverse_number(n):
    pass


# ===== Tests (iske neeche edit mat karo) =====
if __name__ == "__main__":
    check(count_digits, [
        ((1234,), 4),
        ((7,), 1),
        ((0,), 1),
        ((100000,), 6),
    ])
    check(reverse_number, [
        ((1234,), 4321),
        ((1200,), 21),
        ((7,), 7),
        ((0,), 0),
    ])
