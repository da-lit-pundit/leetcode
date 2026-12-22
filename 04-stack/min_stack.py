"""
Problem: Min Stack  (https://leetcode.com/problems/min-stack/)

Brute force: a plain list; getMin() scans the whole list with min() -> O(n) per call.
Better idea: a second stack, the same height as the first, where each level holds the minimum of
             everything at or below it. push adds to both (min(value, min_stack[-1])), pop removes
             from both, so the old minimum comes back by itself and getMin is just min_stack[-1].
             Push to the min stack even when the minimum doesn't change, or the two stacks drift apart.

Time:  O(1)  every operation is one append, pop or read
Space: O(n)  two lists, so twice the values stored
"""


class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value: int) -> None:
        self.stack.append(value)

        if not self.min_stack:
            self.min_stack.append(value)

        else:
            self.min_stack.append(
                min(value, self.min_stack[-1])
            )

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


if __name__ == "__main__":
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    print(s.getMin())  # expected: -3
    s.pop()
    print(s.top())     # expected: 0
    print(s.getMin())  # expected: -2 (the old minimum comes back after -3 is popped)
    t = MinStack()
    t.push(1)
    t.push(1)
    t.pop()
    print(t.getMin())  # expected: 1 (a repeated minimum survives one pop)
