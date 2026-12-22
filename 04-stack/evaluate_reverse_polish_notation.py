"""
Problem: Evaluate Reverse Polish Notation  (https://leetcode.com/problems/evaluate-reverse-polish-notation/)

Brute force: find the first operator, apply it to the two tokens before it, splice the result back
             into the list and start again. Each splice shifts the list, O(n) per operator -> O(n²).
Better idea: a stack. Push numbers. On an operator, pop b (right operand) then a (left operand)
             and push a op b. The single value left at the end is the answer.
             Pop order matters for - and /: "5 8 -" is 5 - 8.
             int(a / b) cuts toward zero as the problem asks: -7 / 2 -> -3, while -7 // 2 would give -4.

Time:  O(n)  each token is pushed once and popped at most once
Space: O(n)  the stack holds the numbers still waiting for an operator
"""


class Solution:
    def evalRPN(self, tokens: list[str]) -> int:

        stack = []

        for c in tokens:
            if c not in ["+", "-", "*", "/"]:
                stack.append(int(c))

            else:
                b = stack.pop()
                a = stack.pop()
                if c == "+":
                    result = a + b

                elif c == "-":
                    result = a - b

                elif c == "*":
                    result = a * b

                elif c == "/":
                    result = int(a / b)

                stack.append(result)

        return stack[-1]


if __name__ == "__main__":
    sol = Solution()
    print(sol.evalRPN(["2", "1", "+", "3", "*"]))    # expected: 9
    print(sol.evalRPN(["4", "13", "5", "/", "+"]))   # expected: 6
    print(sol.evalRPN(["-7", "2", "/"]))             # expected: -3 (cut toward zero, not -4)
    print(sol.evalRPN(["5", "8", "-"]))              # expected: -3 (pop order: 5 - 8)
    print(sol.evalRPN(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]))  # expected: 22
