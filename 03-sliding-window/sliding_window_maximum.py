"""
Problem: Sliding Window Maximum  (https://leetcode.com/problems/sliding-window-maximum/)  (Hard)

Brute force: for every window of size k, scan it for the max -> O(n * k).
Better idea: a monotonic deque of INDICES whose values only go down from front to back,
             so the front is always the max of the current window. For each new index i:
             1. pop from the front any index that has slid out of the window (<= i - k);
             2. pop from the back every index whose value is <= nums[i]: while i is in
                the window it is bigger (or equal and newer), so those can never be the
                max again;
             3. push i on the back;
             4. once the first full window exists (i >= k - 1), the front is the answer.
             Indices, not values: the front check needs to know WHERE a number was.
             dq and result need type hints: mypy --strict can't tell what an empty
             deque() or [] holds.

Time:  O(n)  each index is pushed once and popped at most once
Space: O(k)  the deque only holds indices from the current window (plus the output list)
"""

from collections import deque


class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:

        dq: deque[int] = deque()  # Stores indices, not values
        result: list[int] = []

        for i in range(len(nums)):

            # 1. Remove indices outside the current window
            while dq and dq[0] <= i - k:
                dq.popleft()

            # 2. Remove smaller or equal values from the back
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()

            # 3. Add the current index
            dq.append(i)

            # 4. Record maximum once the first window is complete
            if i >= k - 1:
                result.append(nums[dq[0]])

        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3))  # expected: [3, 3, 5, 5, 6, 7]
    print(sol.maxSlidingWindow([1], 1))                        # expected: [1]
    print(sol.maxSlidingWindow([9, 8, 7, 6], 2))               # expected: [9, 8, 7]  (falling: max leaves from the front)
    print(sol.maxSlidingWindow([1, 2, 3, 4], 2))               # expected: [2, 3, 4]  (rising: each new number clears the deque)
    print(sol.maxSlidingWindow([4, 4, 4], 2))                  # expected: [4, 4]     (equal values)
