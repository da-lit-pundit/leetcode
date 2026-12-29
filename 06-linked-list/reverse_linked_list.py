"""
Problem: Reverse Linked List  (https://leetcode.com/problems/reverse-linked-list/)

Brute force: copy every value into a list, then build a new chain from the end -> a second copy of everything.
Better idea: walk the chain once and turn each arrow to point at the node behind it. Save the next node
             first, because turning the arrow loses the only way to reach it.

Time:  O(n)   each node is visited once, with the same four small steps
Space: O(1)   only prev, curr and next_node, however long the chain is
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        curr = head

        while curr:
            next_node = curr.next
            curr.next = prev

            prev = curr

            curr = next_node

        return prev


def build(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.reverseList(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(s.reverseList(build([1, 2]))) == [2, 1]
    assert to_list(s.reverseList(build([7]))) == [7]
    assert s.reverseList(None) is None
    print("all tests passed")
