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
