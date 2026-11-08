"""
Problem: Contains Duplicate  (https://leetcode.com/problems/contains-duplicate/)

Brute force: compare every pair of numbers -> O(n^2) time.
Better idea: a set keeps only unique values, so if the set is smaller
             than the list, some number appeared more than once.

Time:  O(n)  building the set touches each number once
Space: O(n)  the set can hold up to n numbers
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(nums) != len(set(nums))


if __name__ == "__main__":
    s = Solution()
    print(s.containsDuplicate([1, 2, 3, 1]))  # expected: True
    print(s.containsDuplicate([1, 2, 3, 4]))  # expected: False
    print(s.containsDuplicate([]))            # expected: False
