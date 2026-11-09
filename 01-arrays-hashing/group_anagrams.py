"""
Problem: Group Anagrams  (https://leetcode.com/problems/group-anagrams/)

Brute force: compare every word with every other word -> O(n^2 * k log k).
Better idea: anagrams are equal once sorted ("eat" and "tea" -> "aet"),
             so use the sorted word as a dict key and collect words under it.

Time:  O(n * k log k)  n words, sorting each word of length k
Space: O(n * k)        the dict stores every word
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}

        for word in strs:
            key = "".join(sorted(word))

            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()
    print(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # expected: [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    print(sol.groupAnagrams([""]))   # expected: [['']]
    print(sol.groupAnagrams(["a"]))  # expected: [['a']]
