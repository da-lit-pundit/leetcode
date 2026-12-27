"""
Problem: Find Minimum in Rotated Sorted Array  (https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)

Brute force: look at every number and keep the smallest -> n looks.
Better idea: compare the middle with the RIGHT end. Middle bigger -> the drop is after it, so the
             minimum is to the right. Otherwise mid to right is in order, so the minimum is mid or before it.

Time:  O(log n)  each look at the middle throws away half of what is left
Space: O(1)      left, right and mid
"""


class Solution:
    def findMin(self, nums: list[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]


if __name__ == "__main__":
    s = Solution()
    assert s.findMin([3, 4, 5, 1, 2]) == 1
    assert s.findMin([4, 5, 6, 7, 0, 1, 2]) == 0
    assert s.findMin([11, 13, 15, 17]) == 11
    assert s.findMin([2, 1]) == 1
    assert s.findMin([1]) == 1
    print("all tests passed")
