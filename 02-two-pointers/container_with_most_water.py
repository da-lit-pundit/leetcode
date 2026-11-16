"""
Problem: Container With Most Water  (https://leetcode.com/problems/container-with-most-water/)

Brute force: try every pair of lines -> O(n^2).
Better idea: two pointers, one at each end, so the width starts as big as it can be.
             Area = shorter line * distance between them. Then move the SHORTER line inward:
             the shorter line limits the height, and every other container it could make is
             narrower, so none of them can beat the area just measured. It's done, drop it.
             Moving the taller line can never help: the width shrinks and the height is still
             capped by the shorter line.
             On a tie, moving either one is fine (the else moves right).

Time:  O(n)  each step drops one line
Space: O(1)  two indexes and the best area so far
"""


class Solution:
    def maxArea(self, height: list[int]) -> int:

        left = 0
        right = len(height) - 1

        max_area = 0

        while left < right:
            area = min(height[left], height[right]) * (right - left)

            max_area = max(area, max_area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # expected: 49  (the 8 and the 7, width 7)
    print(sol.maxArea([1, 1]))                       # expected: 1
    print(sol.maxArea([4, 3, 2, 1, 4]))              # expected: 16  (the two ends)
    print(sol.maxArea([1, 2, 1]))                    # expected: 2
