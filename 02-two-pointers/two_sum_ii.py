"""
Problem: Two Sum II - Input Array Is Sorted  (https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)

Brute force: try every pair -> O(n^2). The Two Sum dict also works in O(n), but it needs
             O(n) space and this problem asks for O(1).
Better idea: two pointers, one at each end. Add the two numbers:
             too small -> left += 1: numbers[right] is the biggest number still in play, so
                          numbers[left] is too small with all of them and can't be in the answer.
             too big   -> right -= 1: numbers[left] is the smallest still in play, so
                          numbers[right] is too big with all of them and can't be in the answer.
             Each step rules out one number, and the sorted order is what makes that safe.
             The answer counts from 1, so return left + 1 and right + 1.
             The last return [] is never reached (there's always one answer), but without it
             mypy reports "Missing return statement".

Time:  O(n)  each step rules out one number, so at most n - 1 steps
Space: O(1)  just two indexes
"""


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        left = 0
        right = len(numbers) - 1

        while left < right:

            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]

            elif total < target:
                left += 1

            else:
                right -= 1

        return []


if __name__ == "__main__":
    sol = Solution()
    print(sol.twoSum([2, 7, 11, 15], 9))  # expected: [1, 2]
    print(sol.twoSum([2, 3, 4], 6))       # expected: [1, 3]
    print(sol.twoSum([-1, 0], -1))        # expected: [1, 2]
    print(sol.twoSum([1, 3, 3, 8], 6))    # expected: [2, 3]  (same value twice is fine: different positions)
