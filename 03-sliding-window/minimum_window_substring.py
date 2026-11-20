"""
Problem: Minimum Window Substring  (https://leetcode.com/problems/minimum-window-substring/)  (Hard)

Brute force: check every substring of s, keep the shortest whose letter counts cover t's
             -> O(n^2) substrings, each checked in O(52) -> O(n^2).
Better idea: sliding window that grows, then shrinks.
             need   = how many of each letter t has (Counter(t)).
             window = how many of each letter the current window has.
             have   = how many different letters of t the window has ENOUGH of;
             required = how many different letters t has. The window covers t when
             have == required, so there's no need to compare whole count tables.
             Grow: move right one step; when a letter's count reaches what t needs, have += 1.
             Shrink: while the window still covers t, record it if it's the shortest so far,
             then drop the left letter; if that letter falls below what t needs, have -= 1.
             have only changes at the exact moment a count crosses need[char], which is
             why it's == when growing and < when shrinking.
             window needs the type hint: mypy --strict can't tell what an empty {} holds.

Follow-up: store the best window's start and end (two ints) and slice s once at the end,
           instead of slicing every time a shorter window shows up.

Time:  O(n + m)  n = len(s), m = len(t); each letter of s enters and leaves the window once
Space: O(52) = O(1)  counts for upper- and lowercase letters only
"""

from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t or len(t) > len(s):
            return ""

        need = Counter(t)
        window: dict[str, int] = {}

        have = 0
        required = len(need)

        left = 0
        min_length = float("inf")
        result = ""

        for right in range(len(s)):

            char = s[right]
            window[char] = window.get(char, 0) + 1

            if char in need and window[char] == need[char]:
                have += 1

            while have == required:

                window_length = right - left + 1

                if window_length < min_length:
                    min_length = window_length
                    result = s[left : right + 1]

                left_char = s[left]
                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        return result


if __name__ == "__main__":
    sol = Solution()
    print(repr(sol.minWindow("ADOBECODEBANC", "ABC")))  # expected: 'BANC'
    print(repr(sol.minWindow("a", "a")))                # expected: 'a'
    print(repr(sol.minWindow("a", "aa")))               # expected: ''  (t needs two a's)
    print(repr(sol.minWindow("aa", "aa")))              # expected: 'aa'  (duplicates in t count)
    print(repr(sol.minWindow("ab", "A")))               # expected: ''  (upper and lower case differ)
