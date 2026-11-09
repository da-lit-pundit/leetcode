"""
Problem: Top K Frequent Elements  (https://leetcode.com/problems/top-k-frequent-elements/)

Brute force: count, then sort the numbers by count -> O(n log n) time.
Better idea: bucket sort by frequency. A number can appear at most n times,
             so make buckets 0..n where buckets[f] holds the numbers seen f times,
             then walk the buckets from the highest frequency down until we have k.
             (A heap of size k is the other common answer: O(n log k).)

Time:  O(n)  one pass to count, one to fill buckets, one to walk them
Space: O(n)  the Counter and the buckets
"""
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)

        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        result = []
        for freq in range(len(buckets) - 1, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result

        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2))   # expected: [1, 2]
    print(sol.topKFrequent([1], 1))                   # expected: [1]
    print(sol.topKFrequent([4, 4, 5, 5, 5, 6], 1))    # expected: [5]
