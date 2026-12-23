"""
Problem: Car Fleet  (https://leetcode.com/problems/car-fleet/)

Brute force: simulate the cars moving step by step and merge when one catches another -> slow and fiddly.
Better idea: a car can never pass the car ahead, so sort by position from the target (closest first) and
             work out each car's time to arrive on its own. Keep a stack of fleet arrival times. If a car
             would arrive no later than the fleet in front (time <= top), it catches up and joins that
             fleet; only a car that is slower (time > top) starts a new fleet. Fleets = stack size.

Time:  O(n log n)  the sort; the pass itself is one loop
Space: O(n)        the sorted pairs and the stack
"""


class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:

        cars = sorted(zip(position , speed) , reverse = True)

        stack = []

        for pos , spd in cars:
            time = (target - pos)/ spd

            if not stack or time > stack[-1]:
                stack.append(time)

        return len(stack)


if __name__ == "__main__":
    sol = Solution()
    print(sol.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]))  # expected: 3  (10 & 8 meet at 12; 0 alone; 5 & 3 meet at 6)
    print(sol.carFleet(10, [3], [3]))                           # expected: 1
    print(sol.carFleet(100, [0, 2, 4], [4, 2, 1]))              # expected: 1  (the fastest is at the back: everyone bunches up)
    print(sol.carFleet(10, [6, 8], [3, 2]))                     # expected: 2  (6 arrives at 1.33, 8 at 1.0: 6 never catches 8)
