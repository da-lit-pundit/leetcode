"""
Problem: Largest Rectangle in Histogram  (https://leetcode.com/problems/largest-rectangle-in-histogram/)  (Hard)

Brute force: for every bar, walk left and right until a shorter bar, area = height * width
             -> work grows with the square of the list.
Better idea: a stack of bar INDEXES with heights going up. When a shorter bar arrives, every taller bar
             on the stack has found its right boundary: pop it, its width runs from the new top (the
             first shorter bar on its left) to the current index. A sentinel 0 at the end pops the rest.

Time:  O(n)  each index is pushed once and popped once
Space: O(n)  the stack holds a rising run of bars
"""


class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        heights.append(0)
        stack = []
        max_area = 0

        for i in range(len(heights)):

            while stack and heights[i] < heights[stack[-1]]:

                curr_height = heights[stack.pop()]

                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i

                max_area = max(max_area, curr_height * width)

            stack.append(i)

        return max_area


if __name__ == "__main__":
    sol = Solution()
    print(sol.largestRectangleArea([2, 1, 5, 6, 2, 3]))  # expected: 10  (bars 5 and 6, height 5 x width 2)
    print(sol.largestRectangleArea([2, 4]))              # expected: 4
    print(sol.largestRectangleArea([2, 2, 2]))           # expected: 6   (one flat block)
    print(sol.largestRectangleArea([5, 4, 3, 2, 1]))     # expected: 9   (height 3 x width 3)
    print(sol.largestRectangleArea([0]))                 # expected: 0
