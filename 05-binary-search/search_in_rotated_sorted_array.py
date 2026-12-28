"""
Problem: Search in Rotated Sorted Array  (https://leetcode.com/problems/search-in-rotated-sorted-array/)

Brute force: look at every number until the target shows up -> n looks.
Better idea: cut the list at the middle. At least one side is always in order. If the target fits
             between the two ends of that side, search there; otherwise search the other side.

Time:  O(log n)  each look at the middle throws away half of what is left
Space: O(1)      left, right and mid
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert s.search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert s.search([1], 0) == -1
    assert s.search([3, 1], 1) == 1
    assert s.search([1, 3, 5], 5) == 2
    print("all tests passed")
