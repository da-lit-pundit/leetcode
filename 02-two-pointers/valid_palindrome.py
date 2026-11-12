"""
Problem: Valid Palindrome  (https://leetcode.com/problems/valid-palindrome/)

Brute force: keep only the letters and digits, lowercase them, compare with the reverse:
             cleaned = [c.lower() for c in s if c.isalnum()], then cleaned == cleaned[::-1]
             -> O(n) time, but O(n) extra space for the cleaned copy.
Better idea: two pointers, one at each end, walking inwards. Skip anything that isn't a
             letter or digit, compare the rest lowercased, return False at the first mismatch.
             Nothing is copied, so O(1) extra space.
             After each skip, `continue` goes back to the while, so left < right is checked
             again: the pointers can never cross or run off the end of the string.

Time:  O(n)  each pointer crosses the string at most once
Space: O(1)  just two indexes
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:

            if not s[left].isalnum():
                left += 1
                continue

            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True


if __name__ == "__main__":
    sol = Solution()
    print(sol.isPalindrome("A man, a plan, a canal: Panama"))  # expected: True
    print(sol.isPalindrome("race a car"))                      # expected: False  ("raceacar" reversed is "racaecar")
    print(sol.isPalindrome(" "))                               # expected: True   (nothing left to compare)
    print(sol.isPalindrome("0P"))                              # expected: False  (digits count: "0" vs "p")
