"""
Day 3.5 — LeetCode 125: Valid Palindrome
Link: https://leetcode.com/problems/valid-palindrome/

Problem:
    A phrase is a palindrome if, after converting all uppercase letters into
    lowercase letters and removing all non-alphanumeric characters, it reads
    the same forward and backward. Alphanumeric characters include letters
    and numbers.

    Given a string `s`, return True if it is a palindrome, or False otherwise.

Examples:
    s = "A man, a plan, a canal: Panama" -> True   ("amanaplanacanalpanama")
    s = "race a car"                     -> False  ("raceacar")
    s = " "                              -> True   ("" is a palindrome)

Constraints:
    1 <= s.length <= 2 * 10^5

Interview Tip:
    Use two pointers (`left = 0`, `right = len(s) - 1`) with a `while left < right`
    loop (NOT recursion — because len(s) can be 200,000, which hits Python's
    ~1000 recursion limit!).
    - Skip non-alphanumeric chars using `not s[left].isalnum()` and `not s[right].isalnum()`
    - Compare `s[left].lower() != s[right].lower()`

Target Complexity: O(N) time, O(1) extra space.

Run locally with:
    python3 day03b_recursion_two_pointers/03_leetcode_125.py
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while left < right:
            while left < right and not is_valid(s[left]):
                left += 1
            while left < right and not is_valid(s[right]):
                right -= 1
            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

def is_valid(ch: str) -> bool:
    return ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9")


# ==============================================================================
# Test Runner (Do not edit below this line)
# ==============================================================================
if __name__ == "__main__":
    sol = Solution()
    cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("0P", False),
        ("a.", True),
        ("Madam", True),
        ("12321", True),
        (".,", True),
    ]
    print("--- Testing LeetCode 125: isPalindrome ---")
    for s, expected in cases:
        got = sol.isPalindrome(s)
        status = "PASS" if got == expected else f"FAIL (expected {expected}, got {got})"
        print(f"  isPalindrome({s!r}) -> {status}")
