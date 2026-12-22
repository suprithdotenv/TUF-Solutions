# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def countNodes(self, head: ListNode) -> int:
        count = 0
        while head:
            count += 1
            head = head.next
        return count
