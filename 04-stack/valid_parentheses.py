"""
Problem: Valid Parentheses  (https://leetcode.com/problems/valid-parentheses/)

Brute force: keep deleting any "()", "[]" or "{}" pair from the string until nothing changes;
             valid if the string ends up empty. Each pass is O(n) and there can be n/2 passes -> O(n²).
Better idea: a stack. Push every opener. On a closer, the top of the stack must be its matching
             opener: pop it. An empty stack on a closer, or a wrong type, means False.
             At the end the stack must be empty, or something was left open ("((").

Time:  O(n)  each character is pushed or popped once
Space: O(n)  the stack can hold every opener ("((((")
"""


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
