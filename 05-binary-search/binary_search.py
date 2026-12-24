"""
Problem: Binary Search  (https://leetcode.com/problems/binary-search/)

Brute force: look at every number from the left until the target shows up -> up to n looks.
Better idea: the list is sorted, so look at the middle number. Too small: the target can only be
             on the right, so left = mid + 1. Too big: right = mid - 1. Each look throws away half
             of what is left. When left passes right, nothing is left: return -1.

Time:  O(log n)  each step halves the range: 10,000 numbers need at most 14 steps
Space: O(1)      three numbers: left, right, mid
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:

        left = 0
        right = len(nums) - 1

        while left <= right:

            mid = (left + right) // 2

            if(nums[mid] == target):
                return mid
            
            elif(nums[mid] < target):
                left = mid+1


            else:
                right = mid-1

        return -1


if __name__ == "__main__":
    sol = Solution()
    print(sol.search([-1, 0, 3, 5, 9, 12], 9))   # expected: 4
    print(sol.search([-1, 0, 3, 5, 9, 12], 2))   # expected: -1  (missing: left passes right)
    print(sol.search([5], 5))                    # expected: 0   (one number: needs left <= right)
    print(sol.search([5], -5))                   # expected: -1
    print(sol.search([2, 5], 5))                 # expected: 1   (the right end)
    print(sol.search(list(range(10000)), 9999))  # expected: 9999
