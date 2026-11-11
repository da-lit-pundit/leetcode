"""
Problem: Product of Array Except Self  (https://leetcode.com/problems/product-of-array-except-self/)

Brute force: for each i, multiply all the other numbers -> O(n^2) time.
             (Total product / nums[i] isn't allowed, and breaks when there's a 0.)
Better idea: answer[i] = (product of everything left of i) * (product of everything right of i).
             Pass 1, left to right: store the prefix (left) products in answer.
             Pass 2, right to left: multiply in the postfix (right) products.

Time:  O(n)  two passes
Space: O(1)  extra, not counting the output list (the problem says it doesn't count)
"""


class Solution:

    def productExceptSelf(self, nums: list[int]) -> list[int]:

        n = len(nums)
        answer = [1] * n

        # First pass: Prefix (left products)
        prefix = 1

        for i in range(n):
            answer[i] = prefix
            prefix *= nums[i]

        # Second pass: Postfix (right products)
        postfix = 1

        for i in range(n - 1, -1, -1):
            answer[i] *= postfix
            postfix *= nums[i]

        return answer


if __name__ == "__main__":
    sol = Solution()
    print(sol.productExceptSelf([1, 2, 3, 4]))        # expected: [24, 12, 8, 6]
    print(sol.productExceptSelf([-1, 1, 0, -3, 3]))   # expected: [0, 0, 9, 0, 0]
    print(sol.productExceptSelf([2, 3]))              # expected: [3, 2]
