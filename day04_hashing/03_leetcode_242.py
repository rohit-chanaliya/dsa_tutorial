"""
Day 4 — LeetCode 242: Valid Anagram
Link: https://leetcode.com/problems/valid-anagram/

Problem:
    Given two strings `s` and `t`, return True if `t` is an anagram of `s`,
    and False otherwise.
    (An anagram uses the exact same characters with the exact same frequencies,
    just possibly in a different order.)

Examples:
    s = "anagram", t = "nagaram" -> True
    s = "rat",     t = "car"     -> False

Constraints:
    1 <= s.length, t.length <= 5 * 10^4
    s and t consist of lowercase English letters.

Interview Tip:
    1. Quick edge-case check first: `if len(s) != len(t): return False`
    2. Use a frequency dict (count +1 for chars in `s`, -1 for chars in `t`)
       OR compare two frequency dicts.
    3. Avoid sorting as your final answer (`O(N log N)`) — mention it, then
       solve optimally with hashing!

Target Complexity: O(N) time, O(1) space (at most 26 lowercase letters!).

Run locally with:
    python3 day04_hashing/03_leetcode_242.py
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # TODO: Write your hashing code here (no sorting, no Counter!)
        pass


# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
if __name__ == "__main__":
    sol = Solution()
    cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "a", True),
        ("ab", "a", False),
        ("aacc", "ccac", False),
        ("listen", "silent", True),
        ("", "", True),
    ]
    print("--- Testing LeetCode 242: isAnagram ---")
    for s, t, expected in cases:
        got = sol.isAnagram(s, t)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  isAnagram({s!r}, {t!r}) -> {status}")
