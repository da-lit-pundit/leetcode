"""
Problem: Merge Two Sorted Lists  (https://leetcode.com/problems/merge-two-sorted-lists/)

Brute force: copy every value from both lists into one list, sort it, and build a new chain -> extra memory and a sort.
Better idea: both lists are already sorted, so the smallest node left is always at the front of one of them.
             Attach the smaller front node each time. When one list runs out, attach the rest of the other.

Time:  O(n + m)  each round attaches one node, and no node is attached twice
Space: O(1)      the same nodes are reused; only dummy, tail, curr1 and curr2 are extra
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        curr1 = list1
        curr2 = list2

        dummy = ListNode(0)
        tail = dummy

        while curr1 and curr2:
            if curr1.val <= curr2.val:
                tail.next = curr1
                curr1 = curr1.next
            else:
                tail.next = curr2
                curr2 = curr2.next

            tail = tail.next

        if curr1:
            tail.next = curr1

        if curr2:
            tail.next = curr2

        return dummy.next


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
    assert to_list(s.mergeTwoLists(build([1, 3, 5]), build([2, 4]))) == [1, 2, 3, 4, 5]
    assert to_list(s.mergeTwoLists(build([1, 2, 4]), build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(s.mergeTwoLists(build([]), build([0]))) == [0]
    assert to_list(s.mergeTwoLists(build([5]), build([]))) == [5]
    assert s.mergeTwoLists(None, None) is None
    print("all tests passed")
