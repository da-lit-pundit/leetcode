class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        for c in s:

            if c in "([{":
                stack.append(c)

            else:
                if not stack:
                    return False

                top = stack.pop()

                if (c == ')' and top != '(') or \
               (c == '}' and top != '{') or \
               (c == ']' and top != '['):
                    return False

        return len(stack) == 0


if __name__ == "__main__":
    sol = Solution()
    print(sol.isValid("()[]{}"))  # expected: True
    print(sol.isValid("{[]}"))    # expected: True
    print(sol.isValid("(]"))      # expected: False (wrong type)
    print(sol.isValid("([)]"))    # expected: False (closed in the wrong order)
    print(sol.isValid("]"))       # expected: False (a closer with nothing open)
    print(sol.isValid("(("))      # expected: False (still open at the end)
