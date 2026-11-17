"""
Problem: Best Time to Buy and Sell Stock  (https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

Brute force: try every buy day with every later sell day -> O(n^2).
Better idea: one pass. Keep the cheapest price seen so far (buy_min). On each day, selling
             today earns price - buy_min; keep the best of those in max_profit.
             This is a sliding window: buy_min is the left end, today is the right end, and the
             left end jumps forward whenever a new lowest price shows up.
             max_profit starts at 0, so if the price only falls the answer is 0 (don't trade).
             buy_min starts at prices[0] (LeetCode guarantees at least one price), so everything
             stays an int. Starting at float("inf") also works, but mypy --strict then rejects
             max_profit = max(max_profit, profit), because profit can be a float.

Time:  O(n)  one pass
Space: O(1)  two numbers
"""


class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        buy_min = prices[0]
        max_profit = 0

        for price in prices:
            profit = price - buy_min

            max_profit = max(max_profit, profit)

            buy_min = min(buy_min, price)

        return max_profit


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxProfit([7, 1, 5, 3, 6, 4]))  # expected: 5  (buy at 1, sell at 6)
    print(sol.maxProfit([7, 6, 4, 3, 1]))     # expected: 0  (only falls: don't trade)
    print(sol.maxProfit([2, 4, 1]))           # expected: 2  (the later low of 1 has nothing after it)
    print(sol.maxProfit([5]))                 # expected: 0
