"""
Problem: Two Sum  (https://leetcode.com/problems/two-sum/)

Brute force: check every pair i < j -> O(n^2) time.
Better idea: one pass with a dict of number -> index. For each number,
             if target - number is already in the dict, we found the pair.

Time:  O(n)  one pass, dict lookups are O(1)
Space: O(n)  the dict can hold every number
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in seen:
                return [seen[complement], i]

            seen[num] = i

        return []


if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSum([2, 7, 11, 15], 9))  # expected: [0, 1]
    print(sol.twoSum([3, 2, 4], 6))       # expected: [1, 2]
    print(sol.twoSum([3, 3], 6))          # expected: [0, 1]
