"""
Revision Day 3: Hashing (Counter mat use karna)

Rule: purana solution mat dekho. 15 min try karo, atak gaye toh dekh lo
aur agle din dobara likho.

Run:
    python3 revision/day3_hashing.py
"""

from checker import check


# Har element kitni baar aaya? dict return karo.
# [10, 5, 10] -> {10: 2, 5: 1}
def count_frequencies(arr):
    pass


# LC 242: kya t mein wahi letters utni hi baar hain jitne s mein? (sort mat karna)
# "listen", "silent" -> True
def is_anagram(s, t):
    pass


# ===== Tests (iske neeche edit mat karo) =====
if __name__ == "__main__":
    check(count_frequencies, [
        (([10, 5, 10, 15, 10, 5],), {10: 3, 5: 2, 15: 1}),
        (([1, 1, 1],), {1: 3}),
        (([],), {}),
        (([-1, -1, 0, 2, 0],), {-1: 2, 0: 2, 2: 1}),
    ])
    check(is_anagram, [
        (('anagram', 'nagaram'), True),
        (('rat', 'car'), False),
        (('ab', 'a'), False),
        (('aacc', 'ccac'), False),
        (('listen', 'silent'), True),
    ])
