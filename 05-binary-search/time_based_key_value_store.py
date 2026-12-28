"""
Problem: Time Based Key-Value Store  (https://leetcode.com/problems/time-based-key-value-store/)

Brute force: get looks at every saved value of the key and keeps the newest one that isn't too new -> n looks.
Better idea: the times only go up, so each key's list is already sorted. Binary search for the last
             time <= the one asked for: when mid fits, remember its value and look further right.

Time:  set O(1), get O(log n)  n is the number of values saved under that key; each look halves the list
Space: O(total)                every value ever set is kept; get itself only uses left, right, mid and result
"""


class TimeMap:
    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []

        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""

        values = self.store[key]
        left = 0
        right = len(values) - 1
        result = ""

        while left <= right:
            mid = (left + right) // 2

            if values[mid][0] <= timestamp:
                result = values[mid][1]
                left = mid + 1
            else:
                right = mid - 1

        return result


if __name__ == "__main__":
    t = TimeMap()
    t.set("foo", "bar", 1)
    assert t.get("foo", 1) == "bar"
    assert t.get("foo", 3) == "bar"
    t.set("foo", "bar2", 4)
    assert t.get("foo", 4) == "bar2"
    assert t.get("foo", 5) == "bar2"
    assert t.get("foo", 0) == ""
    assert t.get("nope", 5) == ""
    print("all tests passed")
