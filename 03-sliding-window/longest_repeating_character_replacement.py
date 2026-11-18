"""
Problem: Longest Repeating Character Replacement  (https://leetcode.com/problems/longest-repeating-character-replacement/)

Brute force: for every substring, count its most common letter; it works if
             length - that count <= k -> O(n^2) substrings.
Better idea: sliding window with a count of each letter inside it. Keep the most common
             letter and replace all the others: that costs (window length - its count)
             replacements. While that is more than k, drop letters from the left.
             Every valid window's length is a candidate answer.
             max(char_count.values()) looks at at most 26 letters (only uppercase A-Z),
             so each step is O(26) = O(1).
             char_count needs the type hint: mypy --strict can't tell what an empty {} holds.

Later: the "if" version keeps the highest count ever seen (max_freq) instead of
       recomputing the max, and slides the window instead of shrinking it.
       It's in notes/revision.md, Week 2 · Sliding window.

Time:  O(26 * n) = O(n)  left only moves forward; max() checks at most 26 counts
Space: O(26) = O(1)      one count per letter
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_count: dict[str, int] = {}

        left = 0

        max_length = 0

        for right in range(len(s)):

            char = s[right]

            char_count[char] = char_count.get(char, 0) + 1

            while (right - left + 1) - max(char_count.values()) > k:

                char_count[s[left]] -= 1
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length


if __name__ == "__main__":
    sol = Solution()
    print(sol.characterReplacement("ABAB", 2))     # expected: 4  (replace both A's, or both B's)
    print(sol.characterReplacement("AABABBA", 1))  # expected: 4  ("AABA" -> "AAAA", or "ABBB" -> "BBBB")
    print(sol.characterReplacement("AAAA", 0))     # expected: 4  (nothing to replace)
    print(sol.characterReplacement("ABCDE", 0))    # expected: 1  (no replacements: any one letter)
    print(sol.characterReplacement("A", 0))        # expected: 1
