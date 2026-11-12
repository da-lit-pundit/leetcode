"""
Problem: Longest Consecutive Sequence  (https://leetcode.com/problems/longest-consecutive-sequence/)

Brute force: from every number, count up while the next one exists -> O(n^2).
             Sorting first gives O(n log n), but the problem asks for O(n).
Better idea: put every number in a set. A number starts a run only if num - 1 isn't in the set;
             from each start, count up while num + 1 is in the set.
             The while sits inside the for but only runs from starts, so each number is counted
             once across all the whiles: about 2n steps in total, so O(n).
             Loop over the set, not nums: with many copies of a start, nums would recount the same run.

Time:  O(n)  each number is visited at most twice (once in the for, once in a while)
Space: O(n)  the set
"""


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        num_set = set(nums)
        longest = 0

        for num in num_set:

            if num - 1 not in num_set:

                current_num = num
                count = 1

                while current_num + 1 in num_set:
                    current_num += 1
                    count += 1

                longest = max(longest, count)

        return longest


if __name__ == "__main__":
    sol = Solution()
    print(sol.longestConsecutive([100, 4, 200, 1, 3, 2]))         # expected: 4  (1, 2, 3, 4)
    print(sol.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]))  # expected: 9  (0 to 8)
    print(sol.longestConsecutive([1, 0, 1, 2]))                    # expected: 3  (duplicates count once)
    print(sol.longestConsecutive([]))                              # expected: 0
