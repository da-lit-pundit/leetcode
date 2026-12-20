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
