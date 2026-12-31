"""
Revision Day 5: Merge Sort (pehle sirf merge, phir ho sake toh merge_sort)

Rule: purana solution mat dekho. 15 min try karo, atak gaye toh dekh lo
aur agle din dobara likho.

Run:
    python3 revision/day5_merge_sort.py
"""

from checker import check


# Do sorted lists ko ek sorted list banao. (.sort()/sorted() mat use karna)
# [1, 4, 8], [2, 3, 10] -> [1, 2, 3, 4, 8, 10]
def merge(left, right):
    pass


# LC 912: arr ko Merge Sort se sort karke return karo. Upar wala merge use karo.
# [5, 2, 3, 1] -> [1, 2, 3, 5]
def merge_sort(arr):
    pass


# ===== Tests (iske neeche edit mat karo) =====
if __name__ == "__main__":
    check(merge, [
        (([1, 4, 8], [2, 3, 10]), [1, 2, 3, 4, 8, 10]),
        (([5, 9], [1, 2]), [1, 2, 5, 9]),
        (([], [3, 7]), [3, 7]),
        (([2, 2], [2]), [2, 2, 2]),
    ])
    check(merge_sort, [
        (([5, 2, 3, 1],), [1, 2, 3, 5]),
        (([5, 1, 1, 2, 0, 0],), [0, 0, 1, 1, 2, 5]),
        (([1],), [1]),
        (([],), []),
        (([-5, 3, -1, 0, 2, -5],), [-5, -5, -1, 0, 2, 3]),
    ])
