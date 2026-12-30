"""
Problem: Remove Nth Node From End of List  (https://leetcode.com/problems/remove-nth-node-from-end-of-list/)

Brute force: walk once to count the nodes, then walk again to the one before the target -> two walks.
Better idea: send fast n nodes ahead, then move both together. When fast is on the last node, slow is just
             before the one to remove. If fast runs off the list, the first node is the one to remove.

Time:  O(n)  fast walks the list once
Space: O(1)  only slow and fast, however long the list is
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        slow = head
        fast = head

        for i in range(n):
            fast = fast.next

        if not fast:
            return head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return head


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
    assert to_list(s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 3)) == [1, 2, 4, 5]
    assert to_list(s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 1)) == [1, 2, 3, 4]
    assert to_list(s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 5)) == [2, 3, 4, 5]
    assert to_list(s.removeNthFromEnd(build([1]), 1)) == []
    assert to_list(s.removeNthFromEnd(build([1, 2]), 2)) == [2]
    print("all tests passed")
