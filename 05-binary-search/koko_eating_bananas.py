"""
Problem: Koko Eating Bananas  (https://leetcode.com/problems/koko-eating-bananas/)

Brute force: try speed 1, 2, 3, ... until one finishes in time -> up to max(piles) speeds x n piles.
Better idea: the speeds 1 to max(piles) are sorted by "fast enough?" (no, no, yes, yes), so binary
             search the SPEED: fits -> keep it and look slower, too slow -> drop it and look faster.

Time:  O(n log m)  n piles, m = the biggest pile: halving 1..m takes log m rounds, each adds up all n piles
Space: O(1)        left, right, mid and total_hours
"""


class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)

        while left < right:
            total_hours = 0
            mid = (left + right) // 2

            for i in piles:
                total_hours += (i + mid - 1) // mid

            if total_hours > h:
                left = mid + 1
            else:
                right = mid

        return left


if __name__ == "__main__":
    s = Solution()
    assert s.minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    assert s.minEatingSpeed([1], 1) == 1
    assert s.minEatingSpeed([1000000000], 2) == 500000000
    print("all tests passed")
