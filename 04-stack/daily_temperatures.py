"""
Problem: Daily Temperatures  (https://leetcode.com/problems/daily-temperatures/)

Brute force: for each day, scan forward until a warmer day -> work grows with the square of the list.
Better idea: a stack of INDEXES of days still waiting for a warmer day. When today is warmer
             than the day on top, that day has found its answer: pop it, answer = today - that index.
             Each day is pushed once and popped at most once.

Time:  O(n)  each index enters and leaves the stack once
Space: O(n)  the stack can hold every day (a falling run)
"""


class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        result = [0] * len(temperatures)

        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                top  = stack.pop()
                result[top] = i - top

            stack.append(i)
        
        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))  # expected: [1, 1, 4, 2, 1, 1, 0, 0]
    print(sol.dailyTemperatures([30, 40, 50, 60]))                  # expected: [1, 1, 1, 0]
    print(sol.dailyTemperatures([30, 60, 90]))                      # expected: [1, 1, 0]
    print(sol.dailyTemperatures([90, 80, 70]))                      # expected: [0, 0, 0]  (never warmer: the stack just grows)
