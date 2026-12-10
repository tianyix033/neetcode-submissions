# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import math
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        curr = head
        length = 0
        while curr:
            length += 1
            curr = curr.next
        curr = head
        for i in range(math.ceil(length / 2) - 1):
            curr = curr.next
        mid = curr.next
        curr.next = None
        prev = mid
        curr = mid.next if mid else None
        while curr:
            subseq = curr.next
            curr.next = prev
            prev = curr
            curr = subseq
        if mid:
            mid.next = None
        curr = prev
        while head and curr:
            next_head = head.next
            head.next = curr
            next_curr = curr.next
            curr.next = next_head
            head = next_head
            curr = next_curr