# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head
        length = 0
        while curr:
            length += 1
            curr = curr.next
        arr = [0] * length
        curr = head
        for i in range(0, length, 2):
            arr[i] = curr
            curr = curr.next
        for i in reversed(range(1, length, 2)):
            arr[i] = curr
            curr = curr.next
        for i in range(length - 1):
            arr[i].next = arr[i + 1]
        arr[length - 1].next = None


