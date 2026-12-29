"""
Problem: Linked List Cycle  (https://leetcode.com/problems/linked-list-cycle/)

Brute force: put every visited node in a set and stop when one is already there -> the set grows with the list.
Better idea: two runners from the start, slow moves 1 node and fast moves 2. If the list ends, fast gets there
             first. If there is a cycle, fast gets one node closer to slow every round, so they must meet.

Time:  O(n)  without a cycle fast ends after about n / 2 rounds; with one, they meet within n rounds
Space: O(1)  only slow and fast, however long the list is
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False


def build(values, pos=-1):
    """Build a list; the last node points back to index pos, or to nothing when pos is -1."""
    nodes = [ListNode(value) for value in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    s = Solution()
    assert s.hasCycle(build([1, 2, 3, 4], 1)) is True
    assert s.hasCycle(build([1, 2], 0)) is True
    assert s.hasCycle(build([1], 0)) is True
    assert s.hasCycle(build([1, 2, 3])) is False
    assert s.hasCycle(build([5, 5, 5])) is False
    assert s.hasCycle(build([1])) is False
    assert s.hasCycle(build([])) is False
    print("all tests passed")
