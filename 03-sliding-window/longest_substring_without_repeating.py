"""
Problem: Longest Substring Without Repeating Characters  (https://leetcode.com/problems/longest-substring-without-repeating-characters/)

Brute force: check every substring for repeats -> O(n^2) substrings (O(n^3) if each check rescans).
Better idea: sliding window with a set of the letters inside it. The right end adds one letter
             per step. If that letter is already in the window, move the left end forward,
             removing letters from the set, until the old copy is gone. The window never has
             a repeat, so its length (right - left + 1) is a candidate answer every step.
             The while is inside the for, yet it's O(n): left only moves forward, so each
             letter is added once and removed at most once.
             char_set needs the type hint: mypy --strict can't tell what an empty set() holds.

Time:  O(n)  each letter enters and leaves the window at most once
Space: O(min(n, m))  m = number of different characters possible (the set holds each once)
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        char_set: set[str] = set()

        left = 0
        max_length = 0

        for right in range(len(s)):

            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            char_set.add(s[right])

            max_length = max(max_length, right - left + 1)

        return max_length


if __name__ == "__main__":
    sol = Solution()
    print(sol.lengthOfLongestSubstring("abcabcbb"))  # expected: 3  ("abc")
    print(sol.lengthOfLongestSubstring("bbbbb"))     # expected: 1  ("b")
    print(sol.lengthOfLongestSubstring("pwwkew"))    # expected: 3  ("wke"; "pwke" is not a substring)
    print(sol.lengthOfLongestSubstring("dvdf"))      # expected: 3  ("vdf": left moves past the first d only)
    print(sol.lengthOfLongestSubstring(""))          # expected: 0
    print(sol.lengthOfLongestSubstring(" "))         # expected: 1  (a space counts as a character)
