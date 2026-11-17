"""
Problem: Trapping Rain Water  (https://leetcode.com/problems/trapping-rain-water/)  (Hard)

Brute force: for every bar, scan left and right for the tallest bar on each side
             -> water there = min(tallest left, tallest right) - its height. O(n^2).
Middle way:  precompute two lists, the tallest bar so far from the left and from the right,
             -> O(n) time but O(n) space.
Better idea: two pointers, keeping left_max and right_max as you go. Always move the side
             with the shorter bar:
             if height[left] < height[right], the bar at right is at least as tall as
             everything already passed on the left, so the right side will never be the limit
             at left. The water there is decided by left_max alone: left_max - height[left].
             Same the other way round for right.
             left_max is updated before adding water, so the water added is never negative.

Time:  O(n)  each step moves one pointer
Space: O(1)  two pointers, two maxes and the total
"""


class Solution:
    def trap(self, height: list[int]) -> int:

        left = 0
        right = len(height) - 1

        left_max = 0
        right_max = 0

        water = 0

        while left < right:

            if height[left] < height[right]:

                left_max = max(left_max, height[left])

                water += left_max - height[left]

                left += 1

            else:
                right_max = max(right_max, height[right])

                water += right_max - height[right]

                right -= 1

        return water


if __name__ == "__main__":
    sol = Solution()
    print(sol.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # expected: 6
    print(sol.trap([4, 2, 0, 3, 2, 5]))                    # expected: 9
    print(sol.trap([3, 0, 3]))                             # expected: 3
    print(sol.trap([5, 4, 3, 2, 1]))                       # expected: 0  (only goes down: nothing holds water)
    print(sol.trap([]))                                    # expected: 0  (empty list: the while never runs)
