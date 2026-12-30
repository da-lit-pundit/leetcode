"""
Problem: Reorder List  (https://leetcode.com/problems/reorder-list/)

Brute force: copy the nodes into a list and take from both ends in turn -> the extra list grows with n.
Better idea: three moves. Find the middle with slow/fast and cut there, turn the second half around,
             then take one node from each half in turn. Only arrows change, no node is created.

Time:  O(n)  about n / 2 rounds for each of the three loops, one after another
Space: O(1)  only a few names, however long the list is
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        curr = slow.next
        slow.next = None
        prev = None

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        first = head
        second = prev

        while second:
            next_first = first.next
            next_second = second.next

            first.next = second
            second.next = next_first

            first = next_first
            second = next_second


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


def reordered(values):
    head = build(values)
    Solution().reorderList(head)
    return to_list(head)


if __name__ == "__main__":
    assert reordered([1, 2, 3, 4]) == [1, 4, 2, 3]
    assert reordered([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]
    assert reordered([1, 2, 3, 4, 5, 6, 7]) == [1, 7, 2, 6, 3, 5, 4]
    assert reordered([1]) == [1]
    assert reordered([1, 2]) == [1, 2]
    assert reordered([5, 5, 5]) == [5, 5, 5]
    print("all tests passed")
