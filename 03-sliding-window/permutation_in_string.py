"""
Problem: Permutation in String  (https://leetcode.com/problems/permutation-in-string/)

Brute force: for every substring of s2 with s1's length, sort it and compare with sorted(s1)
             -> O(n * m log m).
Better idea: a permutation has exactly the same letter counts. So keep a window of s2 that is
             always len(s1) long, with a count of each letter in it (26 slots, only 'a'-'z').
             Slide it one step at a time: add the letter coming in on the right, remove the
             one leaving on the left, and compare the two count lists.
             If s1 is longer than s2, no window fits, so the answer is False straight away.
             ord(c) - ord('a') turns a letter into its slot: 'a' -> 0, 'b' -> 1, ... 'z' -> 25.

Follow-up (faster compare): keep a "matches" number, how many of the 26 slots are equal right
             now, and update it only for the two letters that changed. Then each step is O(1)
             instead of comparing 26 slots. Same O(n) overall.

Time:  O(m + 26 * n) = O(n)  m = len(s1), n = len(s2); each step compares 26 counts
Space: O(26) = O(1)          two lists of 26 counts
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        s1_count = [0] * 26
        window_count = [0] * 26

        for i in range(len(s1)):
            s1_count[ord(s1[i]) - ord("a")] += 1
            window_count[ord(s2[i]) - ord("a")] += 1

        if s1_count == window_count:
            return True

        left = 0

        for right in range(len(s1), len(s2)):

            # Add the new character entering the window
            window_count[ord(s2[right]) - ord("a")] += 1

            # Remove the character leaving the window
            window_count[ord(s2[left]) - ord("a")] -= 1

            left += 1

            if s1_count == window_count:
                return True

        return False


if __name__ == "__main__":
    sol = Solution()
    print(sol.checkInclusion("ab", "eidbaooo"))  # expected: True   ("ba" is in s2)
    print(sol.checkInclusion("ab", "eidboaoo"))  # expected: False  (b and a are never next to each other)
    print(sol.checkInclusion("adc", "dcda"))     # expected: True   ("cda", found in the last window)
    print(sol.checkInclusion("abc", "ab"))       # expected: False  (s1 longer than s2)
    print(sol.checkInclusion("a", "a"))          # expected: True   (found in the first window)
