"""
Problem: Valid Anagram  (https://leetcode.com/problems/valid-anagram/)

Brute force: sort both strings and compare -> O(n log n) time.
Better idea: count each character in both strings with Counter;
             anagrams have exactly the same counts.

Time:  O(n + m)  one pass over each string
Space: O(1)      at most 26 lowercase letters in each Counter
"""
from collections import Counter


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)


if __name__ == "__main__":
    sol = Solution()
    print(sol.isAnagram("anagram", "nagaram"))  # expected: True
    print(sol.isAnagram("rat", "car"))          # expected: False
    print(sol.isAnagram("a", "ab"))             # expected: False
