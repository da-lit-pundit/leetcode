"""
Problem: 3Sum  (https://leetcode.com/problems/3sum/)

Brute force: try every three numbers -> O(n^3), and a set to drop repeated triplets.
Better idea: sort, then fix one number nums[i] and run Two Sum II on the rest
             (left = i + 1, right = end) looking for a pair that sums to -nums[i].
             Too small -> left += 1, too big -> right -= 1, same reason as Two Sum II.
             Repeated triplets are avoided in two places, both only work because it's sorted:
             - skip nums[i] if it equals nums[i - 1]: that number already had its turn
             - after a hit, move both pointers, then step past copies of the numbers just used
               ([-2, 0, 0, 2, 2] gives [-2, 0, 2] once, not twice)
             Optional speed-up: once nums[i] > 0 you can break, as three positives can't sum to 0.

Time:  O(n^2)  n choices for i, then one O(n) two-pointer pass each (the sort is O(n log n))
Space: O(1) extra besides the output (Python's sort itself can use up to O(n))
"""


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)):

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])

                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.threeSum([-1, 0, 1, 2, -1, -4]))  # expected: [[-1, -1, 2], [-1, 0, 1]]
    print(sol.threeSum([0, 1, 1]))              # expected: []
    print(sol.threeSum([0, 0, 0]))              # expected: [[0, 0, 0]]
    print(sol.threeSum([0, 0, 0, 0]))           # expected: [[0, 0, 0]]  (skip on i)
    print(sol.threeSum([-2, 0, 0, 2, 2]))       # expected: [[-2, 0, 2]]  (skip after a hit)
