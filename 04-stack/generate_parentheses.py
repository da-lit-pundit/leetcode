"""
Problem: Generate Parentheses  (https://leetcode.com/problems/generate-parentheses/)

Brute force: build every string of 2n brackets (2 choices per slot: 16 strings for n = 2,
             4096 for n = 6) and keep the valid ones.
Better idea: backtracking with two rules. Add "(" while open_count < n, and ")" while
             close_count < open_count: those two rules keep every path valid, so no validity
             check is needed at the end. When the string is 2n long, save it.
             Each call tries "(" first; when that whole branch is done it returns and tries ")".
             path + "(" makes a new string, so nothing needs undoing when a call returns.

Time:  grows like 4 to the power n, divided by n to the power 1.5: 1, 2, 5, 14 answers for n = 1 to 4,
       1430 for n = 8, each built in 2n steps
Space: O(n)  the call stack is at most 2n deep (not counting the output)
"""


class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        result = []

        def backtrack(path, open_count, close_count):

            if len(path) == 2 * n:
                result.append(path)
                return

            if open_count < n:
                backtrack(path + "(", open_count + 1, close_count)

            if close_count < open_count:
                backtrack(path + ")", open_count, close_count + 1)

        backtrack("", 0, 0)

        return result


if __name__ == "__main__":
    sol = Solution()
    print(sol.generateParenthesis(1))  # expected: ['()']
    print(sol.generateParenthesis(2))  # expected: ['(())', '()()']
    print(sol.generateParenthesis(3))  # expected: ['((()))', '(()())', '(())()', '()(())', '()()()']
    print(len(sol.generateParenthesis(4)))  # expected: 14
