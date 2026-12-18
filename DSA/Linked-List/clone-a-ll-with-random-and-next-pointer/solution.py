# Definition of singly linked list:
# class ListNode:
#     def __init__(self, val=0, next=None, random=None):
#         self.val = val
#         self.next = next
#         self.random = random

class Solution:
    def copyRandomList(self, head):
        if not head:
            return None
        cur = head
        while cur:
            copy = ListNode(cur.val)
            copy.next = cur.next
            cur.next = copy
            cur = copy.next
        cur = head
        while cur:
            if cur.random:
                cur.next.random = cur.random.next
            cur = cur.next.next
        dummy = ListNode(0)
        tail = dummy
        cur = head
        while cur:
            copy = cur.next
            cur.next = copy.next
            tail.next = copy
            tail = copy
            cur = cur.next
        return dummy.next
